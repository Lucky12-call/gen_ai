# from dotenv import load_dotenv

# load_dotenv()

# from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint

# llm = HuggingFaceEndpoint(repo_id="deepseek-ai/DeepSeek-V4.1-Flash-1017")

# model=ChatHuggingFace(llm=llm)

# res=model.invoke("explain AI in 20 words")

# print(res)


# local model 
# from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline

# llm = HuggingFacePipeline.from_model_id(
#     model_id="TinyLlama/TinyLlama-1.18-Chat-v1.0",
#     task="test-generation",
#     pipeline_kwargs=  dict(
#         max_new_tokens=512,
#         do_sample=False,
#         repetition_penalty=1.03
#     )
# )

# chat_model = ChatHuggingFace(llm=llm)

# res = chat_model.invoke("explain computer in 20 words")
# print(res)


