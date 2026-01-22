import os
from box.exceptions import BoxValueError
import yaml
from cnnclassifier import logger
import json
import joblib
from ensure import ensure_annotations
from box import ConfigBox
from pathlib import Path
from typing import Path
from typing import Any
import base64

@ensure_annotations
def read_yaml(path_to_yaml: Path) -> ConfigBox:
    """Reads a YAML file and returns its contents as a ConfigBox object.

    Args:
        path_to_yaml (Path): The path to the YAML file.
    Returns:
        ConfigBox: The contents of the YAML file as a ConfigBox object.
    """
    try:
        with open(path_to_yaml, 'r') as yaml_file:
            content = yaml.safe_load(yaml_file)
            logger.info(f"YAML file: {path_to_yaml} loaded successfully")
            return ConfigBox(content)
    except BoxValueError as box_exception:
        raise box_exception
    except Exception as e:
        logger.error(f"Error reading YAML file: {e}")
        raise e
    
    
@ensure_annotations
def write_yaml(path_to_yaml: Path, data: ConfigBox) -> None:
    """Writes a ConfigBox object to a YAML file.

    Args:
        path_to_yaml (Path): The path to the YAML file.
        data (ConfigBox): The data to write to the YAML file.
    """
    try:
        os.makedirs(os.path.dirname(path_to_yaml), exist_ok=True)
        with open(path_to_yaml, 'w') as yaml_file:
            yaml.dump(data.to_dict(), yaml_file)
            logger.info(f"YAML file: {path_to_yaml} written successfully")
    except Exception as e:
        logger.error(f"Error writing YAML file: {e}")
        raise e
    
@ensure_annotations
def save_json(path: Path, data: Any) -> None:
    """Saves data to a JSON file.

    Args:
        path (Path): The path to the JSON file.
        data (Any): The data to save to the JSON file.
    """
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w') as json_file:
            json.dump(data, json_file, indent=4)
            logger.info(f"JSON file: {path} saved successfully")
    except Exception as e:
        logger.error(f"Error saving JSON file: {e}")
        raise e
@ensure_annotations
def load_json(path: Path) -> Any:
    """Loads data from a JSON file.

    Args:
        path (Path): The path to the JSON file.
    Returns:
        Any: The data loaded from the JSON file.
    """
    try:
        with open(path, 'r') as json_file:
            data = json.load(json_file)
            logger.info(f"JSON file: {path} loaded successfully")
            return data
    except Exception as e:
        logger.error(f"Error loading JSON file: {e}")
        raise e
@ensure_annotations
def save_binary(path: Path, data: Any) -> None:
    """Saves data to a binary file using joblib.

    Args:
        path (Path): The path to the binary file.
        data (Any): The data to save to the binary file.
    """
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        joblib.dump(data, path)
        logger.info(f"Binary file: {path} saved successfully")
    except Exception as e:
        logger.error(f"Error saving binary file: {e}")
        raise e
@ensure_annotations
def load_binary(path: Path) -> Any:
    """Loads data from a binary file using joblib.

    Args:
        path (Path): The path to the binary file.
    Returns:
        Any: The data loaded from the binary file.
    """
    try:
        data = joblib.load(path)
        logger.info(f"Binary file: {path} loaded successfully")
        return data
    except Exception as e:
        logger.error(f"Error loading binary file: {e}")
        raise e
    