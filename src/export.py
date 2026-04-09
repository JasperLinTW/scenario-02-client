def export_csv(data: list) -> str:
    return "\n".join(",".join(str(v) for v in row) for row in data)
