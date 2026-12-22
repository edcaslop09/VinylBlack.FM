class menu_obj():

    def __init__(self, title, options=None,):
        self.options = list(options) if options is not None else []

        if "exit" not in [opt.lower() for opt in self.options]:
            self.options.append("exit")
        self.title = title



    def format_title(self):
        title = (f"---------- {self.title} ----------").upper()
        print (title)

    def display(self):

        for number,option in enumerate(self.options, start = 1):
            print (f"[{number}] {option.upper()}")
        

    def ask_user(self):

        while True:
            self.format_title()
            self.display()

            try: 
                user_answer = int(input("Enter one of the options: "))
        
                if user_answer < 1 or user_answer > len(self.options):
 
                    raise ValueError("Enter a valid option from the menu.")

                if user_answer == len(self.options):
                    return None 
                
                return (user_answer-1)
            
            except ValueError:
                print("Enter a valid option from the menu.")
    

