"""
Script para fazer pull de prompts do LangSmith Prompt Hub.

Este script:
1. Conecta ao LangSmith usando credenciais do .env
2. Faz pull dos prompts do Hub
3. Salva localmente em prompts/raw_prompts.yml

SIMPLIFICADO: Usa serialização nativa do LangChain para extrair prompts.
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv
from langchain import hub
from utils import save_yaml, check_env_vars, print_section_header
from langsmith import Client

load_dotenv()
client = Client()

def pull_prompts_from_langsmith():
    prompt = client.pull_prompt("leonanluppi/bug_to_user_story_v1")
    save_yaml(convert_prompt_to_dict(prompt), "prompts/raw_prompts.yml")
    return prompt


def convert_prompt_to_dict(prompt) -> dict:
    """
    Convert a LangChain prompt template to our custom dict for YAML storage
    (metadata, system_prompt, user_prompt_template, examples).

    For LangChain's native serialization (round-trip with load()), use instead:
        from langchain_core.load import dumpd, load
        data = dumpd(prompt)   # save
        prompt = load(data)    # reload
    That format uses "lc", "id", "kwargs" and is not human-friendly YAML.
    """
    prompt_dict = {
        "metadata": {
            "name": "bug_to_user_story_v1",
            "description": "Original prompt for converting bug reports to User Stories",
            "source": "leonanluppi/bug_to_user_story_v1",
            "techniques": [],
            "tags": ["bug-report", "user-story", "original"]
        }
    }

    # Extract messages from ChatPromptTemplate
    if hasattr(prompt, 'messages'):
        for message in prompt.messages:
            if hasattr(message, 'prompt'):
                template = message.prompt.template if hasattr(message.prompt, 'template') else str(message.prompt)
            else:
                template = str(message)

            # Determine message type
            message_type = type(message).__name__.lower()

            if 'system' in message_type:
                prompt_dict['system_prompt'] = template
            elif 'human' in message_type or 'user' in message_type:
                prompt_dict['user_prompt_template'] = template

    # Fallback: try to get template directly
    if 'system_prompt' not in prompt_dict:
        if hasattr(prompt, 'template'):
            prompt_dict['system_prompt'] = prompt.template
        else:
            prompt_dict['system_prompt'] = str(prompt)

    # Add empty examples section (to be filled in optimized version)
    prompt_dict['examples'] = []

    return prompt_dict


def main():
    """Função principal"""
    pull_prompts_from_langsmith()


if __name__ == "__main__":
    sys.exit(main())
