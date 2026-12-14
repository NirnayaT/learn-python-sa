def collect_event(event_name, log_stream=None):
    log_stream = []
    log_stream.append(event_name)

    return log_stream

print(collect_event("Call-1"))
print(collect_event("Call-2"))

