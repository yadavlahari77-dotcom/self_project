class Gym:
    def __init__(self,name,plan_type,timing,time_period,price):
        self.name = name
        self.plan_type = plan_type
        self.timing = timing
        self.time_period = time_period
        self.price = price
    def display(self):
        print("------------------------")
        print(f"Name:{self.name}")
        print(f"Plan:{self.plan_type}")
        print(f"Timing:{self.timing}")
        print(f"Time_period:{self.time_period}")
        print(f"Price:{self.price}")
        print("------------------------")
    def change_plan(self,new_plan,new_timing,new_time,new_price):
        self.plan_type = new_plan
        self.timing = new_timing
        self.time_period=new_time
        self.price= new_price

enrollments ={}
prices = {
    "a" : {
        "a":1500,
        "b":2000,
        "c":5000
    },
    "b" : {
        "a":1700,
        "b":2200,
        "c":5200
    },
    "c":{
        "a":1900,
        "b":2400,
        "c":5400

    }
}
timings = {
    "a":{
        "a": "6am",
        "b": "7pm"
    },
    "b":{
        "a":"8am",
        "b":"5pm"

    },
    "c":{
        "a":"9am",
        "b":"8pm"

    }
}
plans = { "a" : "yoga",
         "b" : "zumba",
         "c" : "excercise"
        #  "d" : "perosnal_training"

}

time_periods = {
    "a":"monthly",
    "b":"quaterly",
    "c":"yearly"
}

while True:
    print("1-add enrollment")
    print("2-display member")
    print("3-change plan")
    print("4-display enrollments")
    print("5-check enrollment")
    print("7-exit")

    choice = input("enter the choice: ")

    if choice == "1" :
     try:
        name = input("enter your name: ")
        if name in enrollments:
            print("------------------------")
            print("you have already enrolled!")
            print("------------------------")
        else:
            
           
            plan_type = input("choose plan - a-yoga , b-zumba , c-excersise : ")
            time_period = input("choose time period - a-monthly , b-quaterly, c-yearly: ")
             
            if((plan_type=="a" or plan_type=="b" or plan_type=="c") and (time_period=="a" or time_period=="b" or time_period=="c") ):
             
               if plan_type == "a" :
                price = prices[plan_type][time_period]
                timing = input("choose timing available - a-6am , b-7pm: ")
               elif plan_type == "b" :
                price = prices[plan_type][time_period]
                timing = input("choose timing available - a-8am , b-5pm: ")
               elif plan_type == "c" :
                price = prices[plan_type][time_period]
                timing = input("choose timing available - a-9am , b-8pm: ")

               enrollments[name] = Gym(name,plans[plan_type],timings[plan_type][timing],time_periods[time_period],price)
               print("------------------------")
               print("you have successfully enrolled!!!")
               print("------------------------")
             
            else:
                print("wrong input")
            
     except:
        print("wrong input")

    elif choice == "2" :
        name = input("enter the name: ")
        
        if name in enrollments:
            enrollments[name].display()
        else:
            print("user doesnot exist")

    elif choice == "3":
      try:
        name = input("enter the name:")
        
        if name in enrollments:
            plan_type = input("choose plan - a-yoga , b-zumba , c-excersise: ")
            time_period = input("choose time period - a-monthly , b-quaterly, c-yearly: ")
            if((plan_type=="a" or plan_type=="b" or plan_type=="c") and (time_period=="a" or time_period=="b" or time_period=="c") ):
             
             
             
               if plan_type == "a" :
                price = prices[plan_type][time_period]
                timing = input("choose timing available - a-6am , b-7pm: ")
               elif plan_type == "b" :
                price = prices[plan_type][time_period]
                timing = input("choose timing available - a-8am , b-5pm: ")
               elif plan_type == "c" :
                price = prices[plan_type][time_period]
                timing = input("choose timing available - a-9am , b-8pm: ")
            
               else:
                print("wrong input")
            # new_plan = input("choose plan - alpha , beta , gama: ")
               enrollments[name].change_plan(plans[plan_type],timings[plan_type][timing],time_periods[time_period],price)
               print("------------------------")
               print("you successfully changed the plan!")
               print("------------------------")

            else:
                print("wrong input")
        else:
           print("you are not enrolled")
      except:
         print("wrong input")

    elif choice == "4":
        if enrollments == {}:
            print("------------------------")
            print("no enrollments")
            print("------------------------")
        else:
         count=0
         for e in enrollments.values():
            count+=1
            e.display();
         print("------------------------")
         print(f"Total number of enrollments = {count}") 
         print("------------------------")
    
  

        
    elif choice == "5":
        plan_type = input("check enrollemnts of a-yoga , b-zumba ,c-excercise: ")
        if(plan_type=="a" or plan_type=="b" or plan_type=="c"):
         count=0
         for name, gym in enrollments.items():
            if gym.plan_type == plans[plan_type]:
                gym.display()
                count+=1
         print(f"Total number of {plans[plan_type]} enrollments = {count}")
         print("------------------------")
        else:
           print("wrong input")
    elif choice == "6":
        break;

    else :
        print("choice not available");