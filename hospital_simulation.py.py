import random

# miscellanius functions______________________________________________________________________________________________


def patient_into():

    print("______________________________________________________________________________________________________________________________")
    print(f"The patient's name is {patient_01.name}, they have ${patient_01.money}, a physical health of "
          f"{patient_01.physical_health}, a mental health of {patient_01.mental_health} a weight of {patient_01.weight} lbs "
          f"and are {patient_01.status}")
    print("______________________________________________________________________________________________________________________________")
    print()


def patient_doc_status_entry():
    print("Entry Status:")

    print(f"{patient_01.name}, ${patient_01.money}, Weight: {patient_01.weight} lbs, PH: {patient_01.physical_health}, "
          f"MH: {patient_01.mental_health}, and is {patient_01.status}")

    print(
        f"Dr. {doctor_01.name}, {doctor_01.oz_gin_consumed} oz of gin consumed, ${doctor_01.money}")
    print("")


def patient_doc_satus_exit():
    print("Exit Status:")

    print(f"{patient_01.name}, ${patient_01.money}, Weight: {patient_01.weight} lbs, PH: {patient_01.physical_health}, "
          f"MH: {patient_01.mental_health}, and is {patient_01.status}")

    print(
        f"Dr. {doctor_01.name}, {doctor_01.oz_gin_consumed} oz of gin consumed, ${doctor_01.money}")
    print("")
    print("--Patient and Doctor are now going to the next room--\n")


def doctor_outro():
    amt_gin_drank = 25 * doctor_01.puke_counter + doctor_01.oz_gin_consumed

    print()
    print("After a long day of seeing 10 patients at the hospital...")
    print(f"Dr. {doctor_01.name} drank {amt_gin_drank} oz of gin, puked {doctor_01.puke_counter} times, "
          f"killed {doctor_01.kill_count} patients while {10 - doctor_01.kill_count} were able to escape,  "
          f"and became ${doctor_01.money} richer...How is this man still allowed to practice medicine!!??")


def patient_outro():

    print("______________________________________________________________________________________________________________________________")
    print("The patient is now leaving the hospital...")
    print(f"The patient's name is {patient_01.name}, they have ${patient_01.money}, a physical health of "
          f"{int(patient_01.physical_health)}, a mental health of {int(patient_01.mental_health)} a weight of "
          f"{int(patient_01.weight)} lbs and are {patient_01.status}")
    print("______________________________________________________________________________________________________________________________")
    print()

# Patient class Doctor Class
# From previous code, patient is updated to spawn with at minnimum 1 health (condition)
# ___________________________________________________________________________________________________________________


class patient:

    def __init__(self):

        list_names = ["Jane", "Jim", "Oscar", "Kelly", "Jeremy", "Anna"]

        self.name = random.choice(list_names)
        self.money = random.randint(0, 4000)
        self.status = "alive"
        self.physical_health = random.randint(1, 100)
        self.weight = random.randint(120, 220)
        self.mental_health = random.randint(0, 100)

    def modify_patient_funds(self, value):
        patient_01.money -= value
        # print(
        # f"The patient has been charged ${value} and now has ${patient_01.money}")
        return patient_01.money

    def modify_physical_health_neg(self, value):
        patient_01.physical_health -= value

        if patient_01.physical_health < 0:
            patient_01.physical_health = 0
        else:
            pass

        patient_01.determine_if_alive()

        # print(f"The patient's health is now {patient_01.physical_health}")
        # print()
        return patient_01.physical_health

    def modify_physical_health_pos(self, value):
        patient_01.physical_health += value

        if patient_01.physical_health > 100:
            patient_01.physical_health = 100
        else:
            pass

        patient_01.determine_if_alive()

        # print(f"The patient's health is now {patient_01.physical_health}")
        # print()
        return patient_01.physical_health

    def modify_mental_health_neg(self, value):
        patient_01.mental_health -= value

        if patient_01.mental_health < 0:
            patient_01.mental_health = 0
        else:
            pass

        patient_01.determine_if_vegetable()

        # print(f"The patient's mental health is now {patient_01.mental_health}")
        # print()
        return patient_01.mental_health

    def modify_mental_health_pos(self, value):
        patient_01.mental_health += value

        if patient_01.mental_health > 100:
            patient_01.mental_health = 100

        # print(f"The patient's mental health is now {patient_01.mental_health}")
        # print()
        return patient_01.mental_health

    def determine_if_alive(self):
        if patient_01.physical_health > 0:
            self.status = "alive"
        else:
            print(f"The patient reached 0 health and has now passed away")
            doctor_01.kill_count += 1
            self.status = "dead"
        return self.status

    def determine_if_vegetable(self):
        if patient_01.mental_health == 0:
            print("The patient has reached vegetable status")

    def modify_patient_weight(self, value):
        patient_01.weight += value
        if patient_01.weight == 0:
            patient_01.weight = 0


class doctor:

    def __init__(self):

        self.name = "Nick"
        self.oz_gin_consumed = 0
        self.money = 0
        self.gin_consumed = True
        self.num_applications = 0
        self.gin_to_consume = 0
        self.puke_counter = 0
        self.kill_count = 0

    def modify_doctor_funds(self, value):
        doctor_profit = value/2
        doctor_01.money += doctor_profit

    def consume_gin(self, amt_gin_rm):

        self.gin_to_consume = random.randint(1, 3)

        if self.gin_to_consume <= amt_gin_rm:
            self.oz_gin_consumed += self.gin_to_consume
            doctor_01.gin_consumed = True
            return doctor_01.oz_gin_consumed

        elif self.gin_to_consume > amt_gin_rm and amt_gin_rm != 0:
            doctor_01.gin_to_consume = amt_gin_rm
            self.oz_gin_consumed += amt_gin_rm
            doctor_01.gin_consumed = True
            return doctor_01.oz_gin_consumed

        else:
            doctor_01.gin_to_consume = 0
            doctor_01.oz_gin_consumed = 0
            print(
                f"Dr. {doctor_01.name} rages because there is no gin in the room. Look out patient, here he comes!")
            print()
            doctor_01.gin_consumed = False
            return doctor_01.gin_consumed

    def puke(self):
        if doctor_01.oz_gin_consumed >= 25:
            self.puke_counter += 1
            print(f"Dr. {doctor_01.name} has puked.")
            doctor_01.oz_gin_consumed = 0
            return doctor_01.oz_gin_consumed
        else:
            pass

    def determine_machine_application(self):

        if doctor_01.gin_consumed == True:
            if doctor_01.oz_gin_consumed <= 6:
                doctor_01.num_applications = 1
                return doctor_01.num_applications

            elif doctor_01.oz_gin_consumed > 6:
                doctor_01.num_applications = self.oz_gin_consumed - 5
                return doctor_01.num_applications

        elif doctor_01.gin_consumed == False:
            if doctor_01.oz_gin_consumed <= 5:
                doctor_01.num_applications = 2
                return doctor_01.num_applications
            if doctor_01.oz_gin_consumed > 5:
                doctor_01.num_applications = 2 * (self.oz_gin_consumed - 5)
                return doctor_01.num_applications


# hospital Machines Classes__________________________________________________________________________________________


class x_ray_machine():

    def __init__(self):
        self.uses = 0
        self.x_ray_explosions = 0
        self.cost = 550
        self.x_ray_admit_status = True

    def charge_patient_x_ray(self):

        if patient_01.money > self.cost:
            print(f"{patient_01.name} has been admitted to the x ray hospital room")
            print()
            patient_01.modify_patient_funds(self.cost)
            doctor_01.modify_doctor_funds(self.cost)
        else:
            x_ray.x_ray_admit_status = False
            print(f"The patient was not admitted to the x_ray room")
            return x_ray.x_ray_admit_status

    def give_x_ray(self):
        # print("The patient has been given an x ray")
        random_number = random.randint(0, 10)
        random_number_01 = random.randint(0, 10)

        if random_number == random_number_01:
            x_ray_damage = patient_01.physical_health // 2

            patient_01.modify_physical_health_neg(x_ray_damage)
            hospital_room_x_ray_01.x_ray_status = False
            self.uses += 1
            self.x_ray_explosions += 1
        else:
            self.uses += 1


class lobotomizer_machine():

    def __init__(self):
        self.uses = 0
        self.cost = 200
        self.name_counter = 0
        self.lobotomizer_admit_status = True

    def charge_patient_lobotomizer(self):

        if patient_01.money > self.cost:
            print(f"{patient_01.name} has been admitted to the lobotomizer room")
            print()
            patient_01.modify_patient_funds(self.cost)
            doctor_01.modify_doctor_funds(self.cost)
        else:
            lobotomizer.lobotomizer_admit_status = False
            print("The patient was not admitted to the lobotomizer room")
            return lobotomizer.lobotomizer_admit_status

    def give_lobotomy(self):

        # per use

        lobotomizer.uses += 1

        patient_01.modify_mental_health_pos(10)
        patient_01.modify_physical_health_pos(3)

        number_01 = random.randint(1, 100)

        for i in range(3):

            number_02 = random.randint(1, 100)
            if number_01 == number_02:
                patient_01.modify_mental_health_neg(patient_01.mental_health)

        list_names = ["Jane", "Jim", "Oscar", "Kelly", "Jeremy", "Anna"]
        number_03 = random.randint(1, 10)
        number_04 = random.randint(1, 10)

        if number_03 == number_04:
            self.name_counter += 1
            new_name = random.choice(list_names)
            patient_01.name = patient_01.name+new_name


class organ_donor_machine():

    def __init__(self):
        self.uses = 0
        self.cost = 100
        self.organ_donor_admit_status = True

    def charge_patient_organ_donor(self):

        if patient_01.money > self.cost:
            print(f"{patient_01.name} has been admitted to the organ donor room")
            print()
            patient_01.modify_patient_funds(self.cost)
            doctor_01.modify_doctor_funds(self.cost)
        else:
            organ_donor.organ_donor_admit_status = False
            print("The patient was not admitted to the organ donor room")
            return organ_donor.organ_donor_admit_status

    def give_organ(self):

        # per use
        organ_donor.uses += 1

        patient_01.modify_mental_health_pos(10)
        patient_01.modify_patient_weight(-10)
        health_loss = random.randint(0, 20)
        patient_01.modify_physical_health_neg(health_loss)

        # 2% chance to kill patient
        number_01 = random.randint(1, 100)
        for i in range(2):
            number_02 = random.randint(1, 100)
            if number_02 == number_01:
                print("Bzzz Bzzz ... The machine fizzled out.")
                patient_01.modify_physical_health_neg(
                    patient_01.physical_health)
                break


class placeboizer_machine():

    def __init__(self):
        self.uses = 0
        self.cost = 500
        self.placeboizer_admit_status = True

    def charge_patient_placeboizer(self):

        if patient_01.money > self.cost:
            print(f"{patient_01.name} has been admitted to the placeboizer room")
            print()
            patient_01.modify_patient_funds(self.cost)
            doctor_01.modify_doctor_funds(self.cost)
        else:
            placeboizer.placeboizer_admit_status = False
            print("The patient was not admitted to the placeboizer room")
            return organ_donor.organ_donor_admit_status

    def apply_placeboizer(self):

        # per use
        placeboizer.uses += 1

        mental_health_increase = (100 - patient_01.mental_health) / 2

        patient_01.modify_mental_health_pos(mental_health_increase)
        patient_01.modify_patient_weight(50)


class pill_dispencer_machine():

    def __init__(self):
        self.uses = 0
        self.cost = 150
        self.number_pills = random.randint(50, 100)
        self.cotton_ball_counter = 0
        self.pill_dispencer_admit_status = True

    def charge_patient_pill_dispencer_machine(self):

        if patient_01.money > self.cost:
            print(f"{patient_01.name} has been admitted to the pharmacy room")
            print()
            patient_01.modify_patient_funds(self.cost)
            doctor_01.modify_doctor_funds(self.cost)
        else:
            pill_dispencer.pill_dispencer_admit_status = False
            print("The patient was not admitted to the pharmacy room")
            return pill_dispencer.pill_dispencer_admit_status

    def dispense_pills(self):

        # per use
        pill_dispencer.uses += 1

        if self.number_pills >= 1:

            random_number = random.randint(1, 4)

            match random_number:

                case '1':
                    patient_01.modify_physical_health_pos(10)
                    patient_01.modify_mental_health_neg(10)
                    self.number_pills -= 1

                case '2':
                    patient_01.modify_physical_health_pos(20)
                    patient_01.mental_health = 0
                    self.number_pills -= 1

                case '3':
                    patient_01.physical_health = 50
                    self.number_pills -= 1

                case '4':
                    patient_01.mental_health = 100
                    patient_01.modify_patient_weight(100)
                    self.number_pills -= 1
        else:
            cotton_ball_counter += 1
            patient_01.modify_mental_health_neg(23)
            patient_01.modify_patient_weight(44)


class liposuctioner_machine():

    def __init__(self):
        self.uses = 0
        self.cost = 750
        self.liposuctioner_admit_status = True

    def charge_patient_liposuctioner(self):

        if patient_01.money > self.cost:
            print(f"{patient_01.name} has been admitted to the liposuctioner room")
            print()
            patient_01.modify_patient_funds(self.cost)
            doctor_01.modify_doctor_funds(self.cost)
        else:
            liposuctioner.liposuctioner_admit_status = False
            print("The patient was not admitted to the liposuctioner room")
            return pill_dispencer.pill_dispencer_admit_status

    def give_liposuction(self):

        # per use
        self.uses += 1

        weight_loss = (0.1 * patient_01.weight) * (-1)
        patient_01.modify_patient_weight(weight_loss)

        if self.uses % 61 == 0:
            print("The liposuctioner malfucntioned and killed the patient...but dont worry, we'll keep this between us.")
            patient_01.modify_mental_health_neg(patient_01.physical_health)

# Hospital Room Classes_____________________________________________________________________________________________


class Hospital_Room_x_ray():

    def __init__(self):
        self.amt_gin_x_ray = 10
        self.x_ray_status = True

    def admit_patient_x_ray(self):

        # check health, check money, charge patient, drink, apply machine

        if patient_01.physical_health > 0:

            x_ray.charge_patient_x_ray()

        if x_ray.x_ray_admit_status == True:
            patient_doc_status_entry()

            hospital_room_x_ray_01.hospital_room_initial_status_x_ray()
            doctor_01.consume_gin(self.amt_gin_x_ray)
            doctor_01.puke()
            doctor_01.determine_machine_application()
            hospital_room_x_ray_01.amt_gin_x_ray -= doctor_01.gin_to_consume
            if hospital_room_x_ray_01.amt_gin_x_ray <= 0:
                hospital_room_x_ray_01.amt_gin_x_ray = 0

            for i in range(int(doctor_01.num_applications)):
                x_ray.give_x_ray()
            if x_ray.x_ray_explosions > 0:
                print("The x ray machine blew up...whoops!")
                print()
            hospital_room_x_ray_01.hospital_room_output_status_x_ray()
            patient_doc_satus_exit()
        doctor_01.gin_consumed = True
        x_ray.x_ray_admit_status = True

    def hospital_room_initial_status_x_ray(self):

        print("Room status at admission:")
        print(f"The x ray machine has been used {x_ray.uses} times")
        print(
            f"There are {hospital_room_x_ray_01.amt_gin_x_ray} oz of gin in the x ray room\n")

    def hospital_room_output_status_x_ray(self):

        amt_gin_final = hospital_room_x_ray_01.amt_gin_x_ray

        if amt_gin_final < 0:
            amt_gin_final = 0

        if hospital_room_x_ray_01.x_ray_status == False:
            print("Room status at exit:")
            print(
                f"There are {amt_gin_final} oz gin in the x ray room")
            # print(
            #     f"The x ray machine blew up {x_ray.x_ray_explosions} times ... whoops")
            print(
                f"Due to {x_ray.x_ray_explosions} explosions, the patient was only successfully x rayed "
                f"{doctor_01.num_applications - x_ray.x_ray_explosions} times")
            print("")
            hospital_room_x_ray_01.x_ray_status = True
            x_ray.x_ray_explosions = 0
        if hospital_room_x_ray_01.x_ray_status == True:
            print("Room status at exit:")
            print(
                f"There are {amt_gin_final} oz of gin in the x ray room.")
            print(
                f"{patient_01.name} was successfully x rayed {doctor_01.num_applications} times")
            print("")


class Hospital_Room_Lobotomizer():

    def __init__(self):
        self.amt_gin_lobotomizer = 10
        self.final_amt_gin = 0

    def admit_patient_lobotomizer(self):

        if patient_01.physical_health > 0:

            lobotomizer.charge_patient_lobotomizer()

            if lobotomizer.lobotomizer_admit_status == True:
                patient_doc_status_entry()

                hospital_room_lobotomizer_01.hospital_room_initial_status_lobotomizer()
                doctor_01.consume_gin(self.amt_gin_lobotomizer)
                doctor_01.puke()
                doctor_01.determine_machine_application()
                hospital_room_lobotomizer_01.amt_gin_lobotomizer -= doctor_01.gin_to_consume
                if hospital_room_lobotomizer_01.amt_gin_lobotomizer <= 0:
                    hospital_room_lobotomizer_01.amt_gin_lobotomizer = 0

                for i in range(int(doctor_01.num_applications)):
                    lobotomizer.give_lobotomy()
                if lobotomizer.name_counter > 0:
                    print("UH-OH!! The patient forgot their name and chose another!")
                    print()
                    lobotomizer.name_counter = 0
                hospital_room_lobotomizer_01.hospital_room_output_status_lobotomizer()
                patient_doc_satus_exit()

        doctor_01.gin_consumed = True
        lobotomizer.lobotomizer_admit_status = True

    def hospital_room_initial_status_lobotomizer(self):

        print("Room status at admission:")
        print(
            f"The lobotomizer machine has been used {lobotomizer.uses} times")
        print(
            f"There are {hospital_room_lobotomizer_01.amt_gin_lobotomizer} oz of gin in the lobotomizer room\n")

    def hospital_room_output_status_lobotomizer(self):

        amt_gin_final = hospital_room_lobotomizer_01.amt_gin_lobotomizer

        if amt_gin_final < 0:
            amt_gin_final = 0

        if amt_gin_final >= 0:
            pass
        else:
            amt_gin_final = 0

        print("Room status at exit:")
        print(
            f"There are {amt_gin_final} oz gin in the lobotomizer room")
        print(
            f"{patient_01.name} was successfully lobotomized {doctor_01.num_applications} times")
        print("")


class Hospital_Room_Organ_Donor():

    def __init__(self):
        self.amt_gin_organ_donor = 10
        self.final_amt_gin = 0

    def admit_patient_organ_donor(self):

        if patient_01.physical_health > 0:

            organ_donor.charge_patient_organ_donor()

            if organ_donor.organ_donor_admit_status == True:
                patient_doc_status_entry()

                hospital_room_organ_donor_01.hospital_room_initial_status_organ_donor()
                doctor_01.consume_gin(self.amt_gin_organ_donor)
                doctor_01.puke()
                doctor_01.determine_machine_application()
                hospital_room_organ_donor_01.amt_gin_organ_donor -= doctor_01.gin_to_consume
                if hospital_room_organ_donor_01.amt_gin_organ_donor <= 0:
                    hospital_room_organ_donor_01.amt_gin_organ_donor = 0

                for i in range(int(doctor_01.num_applications)):
                    organ_donor.give_organ()
                    if patient_01.physical_health == 0:
                        break
                hospital_room_organ_donor_01.hospital_room_output_status_organ_donor()
                patient_doc_satus_exit()
        doctor_01.gin_consumed = True
        organ_donor.organ_donor_admit_status = True

    def hospital_room_initial_status_organ_donor(self):

        print("Room status at admission:")
        print(
            f"The organ donor machine has been used {organ_donor.uses} times")
        print(
            f"There are {hospital_room_organ_donor_01.amt_gin_organ_donor} oz of gin in the organ donor room\n")

    def hospital_room_output_status_organ_donor(self):

        amt_gin_final = hospital_room_organ_donor_01.amt_gin_organ_donor

        if amt_gin_final < 0:
            amt_gin_final = 0

        if amt_gin_final >= 0:
            pass
        else:
            amt_gin_final = 0

        print("Room status at exit:")
        print(
            f"There are {amt_gin_final} oz gin in the organ donor room")
        if patient_01.physical_health > 0:
            print(
                f"{patient_01.name} has successfully donated {doctor_01.num_applications} times")
            print("")
        else:
            print(
                f"{patient_01.name} donated {doctor_01.num_applications} times, but died. Time for a larger harvest...")
            print("")


class Hospital_Room_Placeboizer():

    def __init__(self):
        self.amt_gin_placeboizer = 10
        self.final_amt_gin = 0

    def admit_patient_placeboizer(self):

        if patient_01.physical_health > 0:

            placeboizer.charge_patient_placeboizer()

            if placeboizer.placeboizer_admit_status == True:
                patient_doc_status_entry()

                hospitcal_room_placeboizer_01.hospital_room_initial_status_placeboizer()
                doctor_01.consume_gin(self.amt_gin_placeboizer)
                doctor_01.puke()
                doctor_01.determine_machine_application()
                hospitcal_room_placeboizer_01.amt_gin_placeboizer -= doctor_01.gin_to_consume
                if hospitcal_room_placeboizer_01.amt_gin_placeboizer <= 0:
                    hospitcal_room_placeboizer_01.amt_gin_placeboizer = 0

                for i in range(int(doctor_01.num_applications)):
                    placeboizer.apply_placeboizer()
                hospitcal_room_placeboizer_01.hospital_room_output_status_placeboizer()
                patient_doc_satus_exit()

        doctor_01.gin_consumed = True
        placeboizer.placeboizer_admit_status = True

    def hospital_room_initial_status_placeboizer(self):

        print("Room status at admission:")
        print(
            f"The placeboizer machine has been used {placeboizer.uses} times")
        print(
            f"There are {hospitcal_room_placeboizer_01.amt_gin_placeboizer} oz of gin in the placeboizer room\n")

    def hospital_room_output_status_placeboizer(self):

        amt_gin_final = hospitcal_room_placeboizer_01.amt_gin_placeboizer
        if amt_gin_final < 0:
            amt_gin_final = 0

        if amt_gin_final >= 0:
            pass
        else:
            amt_gin_final = 0

        print("Room status at exit:")
        print(
            f"There are {amt_gin_final} oz gin in the placeboizer room")
        print(
            f"{patient_01.name} was successfully placeboized {doctor_01.num_applications} times")
        print("")


class Hospital_Room_Pharmacy():

    def __init__(self):
        self.amt_gin_pharmacy = 10
        self.final_amt_gin = 0

    def admit_patient_pharmacy(self):

        if patient_01.physical_health > 0:

            pill_dispencer.charge_patient_pill_dispencer_machine()

            if pill_dispencer.pill_dispencer_admit_status == True:
                patient_doc_status_entry()

                hospital_room_pharmacy_01.hospital_room_initial_status_pharmacy()
                doctor_01.consume_gin(self.amt_gin_pharmacy)
                doctor_01.puke()
                doctor_01.determine_machine_application()
                hospital_room_pharmacy_01.amt_gin_pharmacy -= doctor_01.gin_to_consume
                if hospital_room_pharmacy_01.amt_gin_pharmacy <= 0:
                    hospital_room_pharmacy_01.amt_gin_pharmacy = 0

                for i in range(int(doctor_01.num_applications)):
                    pill_dispencer.dispense_pills()
                if pill_dispencer.cotton_ball_counter > 0:
                    print(
                        f"The machine ran out of pills and dispenced a cotton ball!?! and the patient ate it!?! YUCK!!!"
                        f"The patient ate {pill_dispencer.cotton_ball_counter} cotton balls in their delirium..."
                    )
                    pill_dispencer.cotton_ball_counter = 0
                hospital_room_pharmacy_01.hospital_room_output_status_pharmacy()
                patient_doc_satus_exit()

            doctor_01.gin_consumed = True
            pill_dispencer.pill_dispencer_admit_status = True

    def hospital_room_initial_status_pharmacy(self):

        print("Room status at admission:")
        print(
            f"The pharmacy machine has been used {pill_dispencer.uses} times")
        print(
            f"There are {hospital_room_pharmacy_01.amt_gin_pharmacy} oz of gin in the pharmacy room\n")

    def hospital_room_output_status_pharmacy(self):

        amt_gin_final = hospitcal_room_placeboizer_01.amt_gin_placeboizer

        if amt_gin_final < 0:
            amt_gin_final = 0

        if amt_gin_final >= 0:
            pass
        else:
            amt_gin_final = 0

        print("Room status at exit:")
        print(
            f"There are {amt_gin_final} oz gin in the pharmacy room")
        print(
            f"{patient_01.name} successfully took {doctor_01.num_applications} pills")
        print("")


class Hospital_Room_Liposuctioner():

    def __init__(self):
        self.amt_gin_liposuctioner = 10
        self.final_amt_gin = 0

    def admit_patient_liposuctioner(self):

        if patient_01.physical_health > 0:

            liposuctioner.charge_patient_liposuctioner()

            if liposuctioner.liposuctioner_admit_status == True:
                patient_doc_status_entry()

                hospital_room_liposuctioner_01.hospital_room_initial_status_liposuctioner()
                doctor_01.consume_gin(self.amt_gin_liposuctioner)
                doctor_01.puke()
                doctor_01.determine_machine_application()
                hospital_room_liposuctioner_01.amt_gin_liposuctioner -= doctor_01.gin_to_consume
                if hospital_room_liposuctioner_01.amt_gin_liposuctioner <= 0:
                    hospital_room_liposuctioner_01.amt_gin_liposuctioner = 0

                for i in range(int(doctor_01.num_applications)):
                    liposuctioner.give_liposuction()
                    if patient_01.physical_health == 0:
                        break
                hospital_room_liposuctioner_01.hospital_room_output_status_liposuctioner()

        doctor_01.gin_consumed = True
        liposuctioner.liposuctioner_admit_status = True

    def hospital_room_initial_status_liposuctioner(self):

        print("Room status at admission:")
        print(
            f"The liposuctioner machine has been used {liposuctioner.uses} times")
        print(
            f"There are {hospital_room_liposuctioner_01.amt_gin_liposuctioner} oz of gin in the pharmacy room\n")

    def hospital_room_output_status_liposuctioner(self):

        amt_gin_final = hospitcal_room_placeboizer_01.amt_gin_placeboizer

        if amt_gin_final < 0:
            amt_gin_final = 0

        if amt_gin_final >= 0:
            pass
        else:
            amt_gin_final = 0

        print("Room status at exit:")
        print(
            f"There are {amt_gin_final} oz gin in the liposuctioner room")
        if patient_01.physical_health > 0:
            print(
                f"{patient_01.name} was successfully lipsuctioned {doctor_01.num_applications} times")
            print("")
        else:
            print(
                f"{patient_01.name} was successfully lipsuctioned {doctor_01.num_applications-1} times, but died.")


# Class_Definitions_______________________________________________________________________________________________________________
doctor_01 = doctor()
hospital_room_x_ray_01 = Hospital_Room_x_ray()
x_ray = x_ray_machine()
hospital_room_lobotomizer_01 = Hospital_Room_Lobotomizer()
lobotomizer = lobotomizer_machine()
hospital_room_organ_donor_01 = Hospital_Room_Organ_Donor()
organ_donor = organ_donor_machine()
hospitcal_room_placeboizer_01 = Hospital_Room_Placeboizer()
placeboizer = placeboizer_machine()
hospital_room_pharmacy_01 = Hospital_Room_Pharmacy()
pill_dispencer = pill_dispencer_machine()
hospital_room_liposuctioner_01 = Hospital_Room_Liposuctioner()
liposuctioner = liposuctioner_machine()

# Main_Driver____________________________________________________________________________________________________________________

for i in range(10):
    patient_01 = patient()
    patient_into()
    hospital_room_x_ray_01.admit_patient_x_ray()
    hospital_room_lobotomizer_01.admit_patient_lobotomizer()
    hospital_room_organ_donor_01.admit_patient_organ_donor()
    hospitcal_room_placeboizer_01.admit_patient_placeboizer()
    hospital_room_pharmacy_01.admit_patient_pharmacy()
    hospital_room_liposuctioner_01.admit_patient_liposuctioner()
    patient_outro()
doctor_outro()
