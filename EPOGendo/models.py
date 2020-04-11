from otree.api import (
    models, widgets, BaseConstants, BaseSubsession, BaseGroup, BasePlayer,
    Currency as c, currency_range
)
import random
import itertools

doc = """
This is a 2-player Poverty Game first introduced by Hammond(1975). 
The Poverty Game is a version of the standard investment game in which the amount sent by player 1 is tripled.
It was first proposed by
<a href="http://econweb.ucsd.edu/~jandreon/Econ264/papers/Berg%20et%20al%20GEB%201995.pdf" target="_blank">
    Berg, Dickhaut, and McCabe (1995)
</a>.
"""

class Constants(BaseConstants):
    name_in_url = 'EPOGendo'
    players_per_group = 2
    num_rounds = 2

    instructions_template = 'EPOGendo/instructions.html'
    table_template = 'EPOGendo/table.html'

    # Initial amount allocated to players
    endowment_Decider = c(9)
    endowment_Receiver = c(1)
    multiplier = 1


class Subsession(BaseSubsession):
    def creating_session(self):
        if self.round_number == 1:
            colors = itertools.cycle(['BLUE', 'RED'])
            for p in self.get_players():
                p.color = next(colors)
        else:
            for p in self.get_players():
                p.color = p.in_round(self.round_number - 1).color
        self.group_randomly()

    def assign_groups(self):
        all_players = self.get_players()
        blue_players = [p for p in all_players if p.color == 'BLUE']
        red_players = [p for p in all_players if p.color == 'RED']
        player_iter_list = self.get_players()
        print("before:{}".format(player_iter_list))
        player_iter_list.sort(key=lambda x: x.WTP, reverse=True)
        print("after:{}".format(player_iter_list))

        blue_players.sort(key=lambda x: x.WTP, reverse=True)
        red_players.sort(key=lambda x: x.WTP, reverse=True)

        group_matrix = []
        rand_num = random.randint(0, 10)
        for pl in player_iter_list:
            print(("searching for player:{}".format(pl.participant.id_in_session)))

            if pl in all_players:
                all_players.remove(pl)
                if pl.color == "RED":
                    red_players.remove(pl)
                else:
                    blue_players.remove(pl)
                print("WTP is : {}, random number is : {}".format(pl.WTP, rand_num))
                if pl.WTP >= rand_num:
                    print(("player:{} won".format(pl)))
                    if pl.color == 'RED':
                        print(("player:{} is red".format(pl)))
                        if len(red_players) > 0:
                            partner = red_players[0]
                            # partner = random.choice(red_players)
                        else:
                            partner = blue_players[-1]
                            # partner = random.choice(blue_players)
                    elif pl.color == 'BLUE':
                        print(("player:{} is blue".format(pl)))
                        if len(blue_players) > 0:
                            partner = blue_players[0]
                            # partner = random.choice(blue_players)
                        else:
                            partner = red_players[-1]
                            # partner = random.choice(red_players)
                else:
                    print(("player:{} lost".format(pl)))
                    # partner = random.choice(all_players)

                    if pl.color == 'RED':
                        print(("player:{} is red".format(pl)))
                        if len(blue_players) > 0:
                            partner = blue_players[-1]
                            # partner = random.choice(red_players)
                        else:
                            partner = red_players[0]
                            # partner = random.choice(blue_players)
                    elif pl.color == 'BLUE':
                        print(("player:{} is blue".format(pl)))
                        if len(red_players) > 0:
                            partner = red_players[-1]
                            # partner = random.choice(blue_players)
                        else:
                            partner = blue_players[0]
                            # partner = random.choice(red_players)

                print("partner : {}".format(partner))
                print(("all players:{}".format(all_players)))
                all_players.remove(partner)
                if partner.color == "RED":
                    red_players.remove(partner)
                else:
                    blue_players.remove(partner)

                group_matrix.append([pl, partner])

                print(("blue players :{}".format(blue_players)))
                print(("red players:{}".format(red_players)))
                print("group matrix: {}".format(group_matrix))

        self.set_group_matrix(group_matrix)
        print(self.get_group_matrix())


class Group(BaseGroup):
    sent_amount = models.CurrencyField(
        min=0, max=Constants.endowment_Decider-2,
        doc="""Amount sent by P1""",
    )
    expect_decider = models.CurrencyField(
        min=0, max=Constants.endowment_Decider-2,
        doc="""Amount expected by P1""",
    )
    sent_back_amount = models.CurrencyField(
        doc="""Amount sent back by P2""",
        min=c(0), max=Constants.endowment_Decider-2,
    )

    def set_payoffs(self):
        p1 = self.get_player_by_id(1)
        p2 = self.get_player_by_id(2)
        p1.payoff = (Constants.endowment_Decider - self.sent_amount) * (
                Constants.endowment_Receiver + self.sent_back_amount)
        p2.payoff = (Constants.endowment_Decider - self.sent_back_amount) * (
                Constants.endowment_Receiver + self.sent_amount)


class Player(BasePlayer):
    color = models.StringField()
    WTP = models.IntegerField(initial=0)
    overall_payoff = models.IntegerField(initial=0)
    session_random_number = models.IntegerField(initial=10)


    def role(self):
        return {1: 'A', 2: 'B'}[self.id_in_group]



    dep = models.StringField(choices=['STEM (Science, Technology, Engineering and Mathematics)','HASS (Humanities, Arts and Social Sciences)'],
                                    widget=widgets.RadioSelectHorizontal, label="department")

    age = models.StringField(choices=['≤24', '25-29', '30-39', '40-54', '≥55'],
                             widget=widgets.RadioSelectHorizontal,label="age")

    gen = models.StringField(choices=['Female', 'Male'],
                             widget=widgets.RadioSelectHorizontal, label="gender")

    edu = models.StringField(choices=['Undergraduate' , 'Postgraduate' , 'PhD Student'],
                                   widget=widgets.RadioSelectHorizontal, label="education")

    eth = models.StringField(choices=['Turkish', 'Kurdish', 'Arabian', 'Armenian', 'Other','Don’t wish to answer'],
                              widget=widgets.RadioSelectHorizontal, label="ethnicity")

    rel = models.StringField(choices=['Christian ', 'Buddhist' , 'Muslim', 'Jewish','No Religion', 'Other', 'Don’t wish to answer'],
                                  widget=widgets.RadioSelectHorizontal, label="religion")

    inc = models.StringField(choices= ['500-1000', '1000-2000', '2000-3000', '3000-4000', '4000-5000', '5000+'],
                                widget=widgets.RadioSelectHorizontal, label="monthly average income level")

    h_inc = models.StringField(choices= ['500-1000', '1000-2000', '2000-3000', '3000-4000', '4000-5000', '5000+'],
                                widget=widgets.RadioSelectHorizontal, label="monthly average household income level")


    env_cons_1 = models.StringField(choices=['Strongly disaggree','Somewhat disagree','Neither agree nor disagree','Somewhat agree','Strongly agree'], widget=widgets.RadioSelectHorizontal, label="The earth's resources are infinite and should be used to the fullest to increase the human standard of living.")

    env_cons_2 = models.StringField(choices=[ 'Strongly disaggree' , 'Somewhat disagree' , 'Neither agree nor disagree' , 'Somewhat agree' , 'Strongly agree' ], widget=widgets.RadioSelectHorizontal, label="Every person should stop increasing their consumption of products so that our resources will last longer.")

    env_cons_3 = models.StringField(choices=[ 'Strongly disaggree' , 'Somewhat disagree' , 'Neither agree nor disagree' , 'Somewhat agree' , 'Strongly agree' ], widget=widgets.RadioSelectHorizontal, label="This country needs more restrictions on residential development (construction of new mall on farmland, new subdivisions ect.).")

    env_cons_4 = models.StringField(choices=[ 'Strongly disaggree' , 'Somewhat disagree' , 'Neither agree nor disagree' , 'Somewhat agree' , 'Strongly agree' ], widget=widgets.RadioSelectHorizontal, label="I attend environmental/conservation group meetings (Green Peace, TEMA etc.).")

    env_cons_5 = models.StringField(choices=[ 'Strongly disaggree' , 'Somewhat disagree' , 'Neither agree nor disagree' , 'Somewhat agree' , 'Strongly agree' ], widget=widgets.RadioSelectHorizontal, label="I have started/joined consumer boycott programs aimed at companies that produce excess pollution.")

    env_cons_6 = models.StringField(choices=[ 'Strongly disaggree' , 'Somewhat disagree' , 'Neither agree nor disagree' , 'Somewhat agree' , 'Strongly agree' ], widget=widgets.RadioSelectHorizontal, label="Whenever no one is looking I litter.")

    env_cons_7 = models.StringField(choices=[ 'Strongly disaggree' , 'Somewhat disagree' , 'Neither agree nor disagree' , 'Somewhat agree' , 'Strongly agree' ], widget=widgets.RadioSelectHorizontal, label="My involvement in environmental activities today will help save the environment for future generations.")

    env_cons_8 = models.StringField(choices=[ 'Strongly disaggree' , 'Somewhat disagree' , 'Neither agree nor disagree' , 'Somewhat agree' , 'Strongly agree' ], widget=widgets.RadioSelectHorizontal, label="The whole pollution issue has never upset me too much, as I feel it’s somewhat overrated.")

    env_cons_9 = models.StringField(choices=[ 'Strongly disaggree' , 'Somewhat disagree' , 'Neither agree nor disagree' , 'Somewhat agree' , 'Strongly agree' ], widget=widgets.RadioSelectHorizontal, label="I get angry when I think about the harm being done to plant and animal life by pollution.")

    env_cons_10 = models.StringField(choices=[ 'Strongly disaggree' , 'Somewhat disagree' , 'Neither agree nor disagree' , 'Somewhat agree' , 'Strongly agree' ], widget=widgets.RadioSelectHorizontal, label="I consume organic products.")


    investment_options_1 = models.StringField(choices = ['8₺ with probability %10 and 6,4₺ with probability %90','15,4₺ with probability %10 and 0,4₺ with probability %90'], widget=widgets.RadioSelectHorizontal,label=" " )

    investment_options_2 = models.StringField(choices = ['8₺ with probability %20 and 6,4₺ with probability %80','15,4₺ with probability %20 and 0,4₺ with probability %80'], widget=widgets.RadioSelectHorizontal,label=" " )

    investment_options_3 = models.StringField(choices = ['8₺ with probability %30 and 6,4₺ with probability %70','15,4₺ with probability %30 and 0,4₺ with probability %70'], widget=widgets.RadioSelectHorizontal,label=" " )

    investment_options_4 = models.StringField(choices = ['8₺ with probability %40 and 6,4₺ with probability %60','15,4₺ with probability %40 and 0,4₺ with probability %60'], widget=widgets.RadioSelectHorizontal,label=" " )

    investment_options_5 = models.StringField(choices = ['8₺ with probability %50 and 6,4₺ with probability %50','15,4₺ with probability %50 and 0,4₺ with probability %50'], widget=widgets.RadioSelectHorizontal,label=" " )

    investment_options_6 = models.StringField(choices = ['8₺ with probability %60 and 6,4₺ with probability %70','15,4₺ with probability %60 and 0,4₺ with probability %40'], widget=widgets.RadioSelectHorizontal,label=" " )

    investment_options_7 = models.StringField(choices = ['8₺ with probability %70 and 6,4₺ with probability %30','15,4₺ with probability %70 and 0,4₺ with probability %30'], widget=widgets.RadioSelectHorizontal,label=" " )

    investment_options_8 = models.StringField(choices = ['8₺ with probability %80 and 6,4₺ with probability %20','15,4₺ with probability %80 and 0,4₺ with probability %20'], widget=widgets.RadioSelectHorizontal,label=" " )

    investment_options_9 = models.StringField(choices = ['8₺ with probability %90 and 6,4₺ with probability %10','15,4₺ with probability %30 and 0,4₺ with probability %10'], widget=widgets.RadioSelectHorizontal,label=" " )

    investment_options_10 = models.StringField(choices = ['8₺ with probability %100 and 6,4₺ with probability %0','15,4₺ with probability %100 and 0,4₺ with probability %0'], widget=widgets.RadioSelectHorizontal,label=" " )

    fate = models.StringField(choices=[ 'Strongly disaggree' , 'Somewhat disagree' , 'Neither agree nor disagree' , 'Somewhat agree' , 'Strongly agree' ], widget=widgets.RadioSelectHorizontal, label="I believe in fate and it is not all free will.")

    believe = models.StringField(choices=[ 'Strongly disaggree' , 'Somewhat disagree' , 'Neither agree nor disagree' , 'Somewhat agree' , 'Strongly agree' ], widget=widgets.RadioSelectHorizontal, label="I don't pray alone excluding to attend services/ceremonies at the place of worship.")


