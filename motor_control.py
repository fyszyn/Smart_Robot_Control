
#adding class
class Motor:
    def __init__(self, name):
        self.name = name
        self.speed = 0
        self.is_running = False
        self.direction = "Forward"

    def start(self):
        self.is_running = True
        print(f" {self.name} started")

    def stop(self):
        self.is_running = False
        self.speed = 0
        print(f" {self.name} started")

    def increase_speed(self):
        if not self.is_running:
            print(f"Cannot increase speed. Start {self.name} first!")
            return
        if self.speed < 100:
            self.speed = min(100, self.speed + 10)
            print(f"{self.name} speed increased to {self.speed}%.")
        else:
            print(f"{self.name} is already at maximum speed (100%).")   
        
            

    def decrease_speed(self):
        if not self.is_running:
            print(f"Cannot decrease speed. Start {self.name} first!")
            return
        if self.speed > 0:
            self.speed = max(0, self.speed - 10)
            print(f"{self.name} speed decreased to {self.speed}%.")
        else:
            print(f"{self.name} is already at minimum speed (0%).")
       
    def reverse(self):
        if not self.is_running:
            print(f"Cannot reverse direction. Start {self.name} first!")
            return
        if self.speed != 0:
            print("{self.name} not stationary ")
        self.direction = "Reverse" if self.direction == "Forward" else "Forward"
        print(f"{self.name} direction switched to {self.direction}.")  

    def reset_speed(self):
        if not self.is_running:
            print(f"Cannot reset speed. Start {self.name} first!")
            return
        self.speed = 50
        print(f"{self.name} speed reset to default ({self.speed}%).")

    def show_status(self):
        
        state = "ON" if self.is_running else "OFF"
        print(f"[{self.name}] Status: {state} | Speed: {self.speed}% | Direction: {self.direction} ")
        



'''
motor_speed = 0
motor_status = False


def start_motor():
    global motor_status

    motor_status = True
    print("Motor started.")


def stop_motor():
    global motor_status, motor_speed

    motor_status = False
    motor_speed = 0
    print("Motor stopped.")


def increase_speed():
    global motor_speed

    if not motor_status:
        print("Start the motor first.")
        return

    motor_speed = min(100, motor_speed + 10)
    print("Motor speed:", motor_speed, "%")


def decrease_speed():
    global motor_speed

    if not motor_status:
        print("Start the motor first.")
        return

    motor_speed = max(0, motor_speed - 10)
    print("Motor speed:", motor_speed, "%")


def show_status():
    status = "ON" if motor_status else "OFF"
    print("\\n----- MOTOR STATUS -----")
    print("Status:", status)
    print("Speed:", motor_speed, "%")   '''


def motor_menu(motor):
    # leftmotor = Motor("left_motor")
    # rightmotor = Motor("right_motor")
    
    while True:
        print("===== MOTOR CONTROL =====")
        print("1. Start Motor")
        print("2. Stop Motor")
        print("3. Increase Speed")
        print("4. Decrease Speed")
        print("5. Show Status")
        print("6. Change direction")
        print("7. Reset speed")
        print("8. Back to Main Menu")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            motor.start()
        elif choice == "2":
            motor.stop()
        elif choice == "3":
            motor.increase_speed()
        elif choice == "4":
            motor.decrease_speed()
        elif choice == "5":
            motor.show_status()
        elif choice == "6":
            motor.reverse()
        elif choice == "7":
            motor.reset_speed()    
        elif choice == "8":
            break
        else:
            print("Invalid choice. Try again.")