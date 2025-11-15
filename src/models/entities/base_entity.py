class BaseEntity:
    def __str__(self):
        lines = [f"{self.__class__.__name__}:"]
        
        for key, value in self.__dict__.items():
            clean_key = key.split("__")[-1]
            lines.append(f"  {clean_key} = {value!r}")
        
        return "\n".join(lines)
