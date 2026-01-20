from ai import chain
def generate_response(text:str, style:str)->str:
    try:
        return chain.invoke({'topic':text, 'style':style})
    except Exception as e:
        return f"Error: {str(e)}"