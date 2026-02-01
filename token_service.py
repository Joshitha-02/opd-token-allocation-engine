def allocate_token(slot, token):
    if len(slot["tokens"]) < slot["capacity"]:
        slot["tokens"].append(token)
        return True

    if token["type"] == "emergency":
        slot["tokens"].append(token)
        return True

    return False


def cancel_token(slot, token_id):
    slot["tokens"] = [t for t in slot["tokens"] if t["id"] != token_id]
