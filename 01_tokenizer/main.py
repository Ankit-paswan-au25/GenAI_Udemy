import tiktoken


enc = tiktoken.get_encoding("cl100k_base")
tokens = enc.encode("Hello, world!")
decodedToken = enc.decode(tokens)
print("token created",tokens)
print("decoded token",decodedToken)

enc2 = tiktoken.encoding_for_model("gpt-4o")
tokens2 = enc2.encode("Hello, world!")
decodedToken2 = enc2.decode(tokens2)
print("token created",tokens2)
print("decoded token",decodedToken2)