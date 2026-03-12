def say_hello(name: str = "World") -> str:
    """
    返回问候语
    
    Args:
        name: 要问候的名字，默认为 "World"
        
    Returns:
        问候语字符串
    """
    return f"Hello, {name}!"


def say_goodbye(name: str = "World") -> str:
    """
    返回告别语
    
    Args:
        name: 要告别的名字，默认为 "World"
        
    Returns:
        告别语字符串
    """
    return f"Goodbye, {name}!"


if __name__ == "__main__":
    print(say_hello())
    print(say_goodbye())
