"""Helper functions for LLM"""

import json
from pydantic import BaseModel
from src.llm.models import get_model, get_model_info
from src.utils.progress import progress
from src.graph.state import AgentState


def call_llm(
    prompt: any,
    pydantic_model: type[BaseModel],
    agent_name: str | None = None,
    state: AgentState | None = None,
    max_retries: int = 3,
    default_factory=None,
) -> BaseModel:
    """
    Makes an LLM call with retry logic, handling both JSON supported and non-JSON supported models.

    Args:
        prompt: The prompt to send to the LLM
        pydantic_model: The Pydantic model class to structure the output
        agent_name: Optional name of the agent for progress updates and model config extraction
        state: Optional state object to extract agent-specific model configuration
        max_retries: Maximum number of retries (default: 3)
        default_factory: Optional factory function to create default response on failure

    Returns:
        An instance of the specified Pydantic model
    """
    
    # Extract model configuration if state is provided and agent_name is available
    if state and agent_name:
        model_name, model_provider = get_agent_model_config(state, agent_name)
    else:
        # Use system defaults when no state or agent_name is provided
        model_name = "gpt-4o"
        model_provider = "OpenAI"

    # Extract API keys from state if available
    api_keys = None
    if state:
        request = state.get("metadata", {}).get("request")
        if request and hasattr(request, 'api_keys'):
            api_keys = request.api_keys

    model_info = get_model_info(model_name, model_provider)
    llm = get_model(model_name, model_provider, api_keys)

    # For non-JSON support models, we can use structured output
    if not (model_info and not model_info.has_json_mode()):
        llm = llm.with_structured_output(
            pydantic_model,
            method="json_mode",
        )

    # Call the LLM with retries
    last_error = None
    for attempt in range(max_retries):
        try:
            # Call the LLM
            result = llm.invoke(prompt)

            # For non-JSON support models, we need to extract and parse the JSON manually
            if model_info and not model_info.has_json_mode():
                parsed_result = extract_json_from_response(result.content)
                if parsed_result:
                    return pydantic_model(**parsed_result)
                else:
                    raise ValueError(f"Could not extract valid JSON from response: {result.content[:200]}...")
            else:
                # For structured output, validate the result
                if isinstance(result, pydantic_model):
                    return result
                elif hasattr(result, 'content'):
                    # Try to parse as JSON if it's a message object
                    try:
                        import json
                        parsed_result = json.loads(result.content)
                        return pydantic_model(**parsed_result)
                    except (json.JSONDecodeError, TypeError):
                        # Try to extract JSON from markdown
                        parsed_result = extract_json_from_response(result.content)
                        if parsed_result:
                            return pydantic_model(**parsed_result)
                        else:
                            raise ValueError(f"Could not parse response: {result.content[:200]}...")
                else:
                    # Direct dictionary response
                    try:
                        return pydantic_model(**result)
                    except Exception:
                        raise ValueError(f"Invalid response format: {str(result)[:200]}...")

        except Exception as e:
            last_error = e
            if agent_name:
                progress.update_status(agent_name, None, f"LLM error - retry {attempt + 1}/{max_retries}: {str(e)[:50]}")
            
            print(f"⚠️  LLM call attempt {attempt + 1} failed for {agent_name}: {e}")
            
            # Print more details for debugging
            if attempt == 0:  # Only on first attempt to avoid spam
                print(f"   Debug info: model={model_name}, provider={model_provider}")
                if hasattr(e, '__dict__'):
                    print(f"   Error details: {str(e)[:100]}...")

            if attempt == max_retries - 1:
                print(f"❌ LLM call failed after {max_retries} attempts for {agent_name}")
                print(f"   Model: {model_name} ({model_provider})")
                print(f"   Final error: {last_error}")
                
                # Use default_factory if provided, otherwise create a basic default
                if default_factory:
                    return default_factory()
                return create_default_response(pydantic_model)

    # This should never be reached due to the retry logic above
    return create_default_response(pydantic_model)


def create_default_response(model_class: type[BaseModel]) -> BaseModel:
    """Creates a safe default response based on the model's fields."""
    default_values = {}
    for field_name, field in model_class.model_fields.items():
        if field.annotation == str:
            default_values[field_name] = "Error in analysis, using default"
        elif field.annotation == float:
            default_values[field_name] = 0.0
        elif field.annotation == int:
            default_values[field_name] = 0
        elif hasattr(field.annotation, "__origin__") and field.annotation.__origin__ == dict:
            default_values[field_name] = {}
        else:
            # For other types (like Literal), try to use the first allowed value
            if hasattr(field.annotation, "__args__"):
                default_values[field_name] = field.annotation.__args__[0]
            else:
                default_values[field_name] = None

    return model_class(**default_values)


def extract_json_from_response(content: str) -> dict | None:
    """Extracts JSON from markdown-formatted response or plain text."""
    import json
    import re
    
    try:
        # First, try to parse the entire content as JSON
        try:
            return json.loads(content.strip())
        except json.JSONDecodeError:
            pass
        
        # Try to find JSON in markdown code blocks
        json_patterns = [
            r'```json\s*\n(.*?)\n```',  # ```json ... ```
            r'```\s*\n(.*?)\n```',      # ``` ... ```
            r'`(.*?)`',                 # `...`
        ]
        
        for pattern in json_patterns:
            matches = re.findall(pattern, content, re.DOTALL)
            for match in matches:
                try:
                    return json.loads(match.strip())
                except json.JSONDecodeError:
                    continue
        
        # Try to find JSON-like structure in the text
        # Look for { ... } patterns
        brace_pattern = r'\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}'
        matches = re.findall(brace_pattern, content, re.DOTALL)
        for match in matches:
            try:
                return json.loads(match.strip())
            except json.JSONDecodeError:
                continue
        
        # Last resort: try to extract key-value pairs manually
        # Look for patterns like "signal": "bullish", "confidence": 85.0
        signal_match = re.search(r'"signal":\s*"([^"]+)"', content)
        confidence_match = re.search(r'"confidence":\s*([0-9.]+)', content)
        reasoning_match = re.search(r'"reasoning":\s*"([^"]+)"', content)
        
        if signal_match and confidence_match:
            return {
                "signal": signal_match.group(1),
                "confidence": float(confidence_match.group(1)),
                "reasoning": reasoning_match.group(1) if reasoning_match else "Extracted from partial response"
            }
            
    except Exception as e:
        print(f"Error extracting JSON from response: {e}")
    
    return None


def get_agent_model_config(state, agent_name):
    """
    Get model configuration for a specific agent from the state.
    Falls back to global model configuration if agent-specific config is not available.
    Always returns valid model_name and model_provider values.
    """
    request = state.get("metadata", {}).get("request")
    
    if request and hasattr(request, 'get_agent_model_config'):
        # Get agent-specific model configuration
        model_name, model_provider = request.get_agent_model_config(agent_name)
        # Ensure we have valid values
        if model_name and model_provider:
            return model_name, model_provider.value if hasattr(model_provider, 'value') else str(model_provider)
    
    # Fall back to global configuration (system defaults)
    model_name = state.get("metadata", {}).get("model_name") or "gpt-4.1"
    model_provider = state.get("metadata", {}).get("model_provider") or "OPENAI"
    
    # Convert enum to string if necessary
    if hasattr(model_provider, 'value'):
        model_provider = model_provider.value
    
    return model_name, model_provider
