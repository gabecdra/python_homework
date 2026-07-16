import traceback

try:
    # Open diary.txt in append mode
    with open("diary.txt", "a") as file:
        first_prompt = True
        
        while True:
            # Show different prompts based on whether it's the first line
            if first_prompt:
                line = input("What happened today? ")
                first_prompt = False
            else:
                line = input("What else? ")
            
            # Write the line to the file with a newline
            file.write(line + "\n")
            
            # Check if the user wants to stop
            if line == "done for now":
                break
                
except Exception as e:
    # Handle exceptions and print stack trace
    trace_back = traceback.extract_tb(e.__traceback__)
    stack_trace = list()
    for trace in trace_back:
        stack_trace.append(f'File : {trace[0]} , Line : {trace[1]}, Func.Name : {trace[2]}, Message : {trace[3]}')
    print(f"Exception type: {type(e).__name__}")
    message = str(e)
    if message:
        print(f"Exception message: {message}")
    print(f"Stack trace: {stack_trace}")


