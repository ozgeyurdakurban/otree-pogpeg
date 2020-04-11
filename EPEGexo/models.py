from otree.api import (
    models, widgets, BaseConstants, BaseSubsession, BaseGroup, BasePlayer,
    Currency as c, currency_range
)
import random
import itertools

doc = """
This is a Pension Game first introduced by Hammond(1975). 
The Pension Game is a version of the standard investment game in which the amount sent by player 1 is tripled.
It was first proposed by
<a href="http://econweb.ucsd.edu/~jandreon/Econ264/papers/Berg%20et%20al%20GEB%201995.pdf" target="_blank">
    Berg, Dickhaut, and McCabe (1995)
</a>.
"""

class Constants(BaseConstants):
    name_in_url = 'EPEGexo'
    players_per_group = 8
    num_rounds = 2

    instructions_template = 'EPEGexo/instructions.html'
    table_template = 'EPEGexo/table.html'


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
        rol_lst = ['P2', 'P3', 'P4', 'P5', 'P6', 'P7']
        for p in self.get_players():
            round = self.round_number if self.round_number <= 8 else self.round_number - 8
            if p.id_in_subsession == round:
                p.rol = 'P1'
            elif p.id_in_subsession == (9 - round):
                p.rol = 'P8'
            else:
                random.shuffle(rol_lst)
                p.rol = rol_lst.pop(0)
        for p in self.get_players():
            print('P{0}:{1}'.format(p.id_in_subsession, p.rol))
        print('---------------')



class Group(BaseGroup):


    sent_2 = models.CurrencyField(
        min=0, max=Constants.endowment_Decider-2,
        doc="""Amount sent by P2""",
    )
    expect_2 = models.CurrencyField(
        min=0, max=Constants.endowment_Decider-2,
        doc="""Amount expected by P2""",
    )
    sent_3 = models.CurrencyField(
        min=0, max=Constants.endowment_Decider - 2,
        doc="""Amount sent by P3""",
    )
    expect_3 = models.CurrencyField(
        min=0, max=Constants.endowment_Decider-2,
        doc="""Amount expected by P2""",
    )
    sent_4 = models.CurrencyField(
        min=0, max=Constants.endowment_Decider - 2,
        doc="""Amount sent by P4""",
            )
    expect_4 = models.CurrencyField(
        min=0, max=Constants.endowment_Decider-2,
        doc="""Amount expected by P2""",
    )
    sent_5 = models.CurrencyField(
        min=0, max=Constants.endowment_Decider - 2,
        doc="""Amount sent by P5""",
    )
    expect_5 = models.CurrencyField(
        min=0, max=Constants.endowment_Decider-2,
        doc="""Amount expected by P2""",
    )
    sent_6 = models.CurrencyField(
        min=0, max=Constants.endowment_Decider - 2,
        doc="""Amount sent by P6""",
    )
    expect_6 = models.CurrencyField(
        min=0, max=Constants.endowment_Decider-2,
        doc="""Amount expected by P2""",
    )
    sent_7 = models.CurrencyField(
        min=0, max=Constants.endowment_Decider - 2,
        doc="""Amount sent by P7""",
    )
    expect_7 = models.CurrencyField(
        min=0, max=Constants.endowment_Decider-2,
        doc="""Amount expected by P2""",
    )
    sent_8 = models.CurrencyField(
        min=0, max=Constants.endowment_Decider - 2,
        doc="""Amount sent by P8""",
    )

    def set_payoffs(self):

        for pl in self.get_players():
            if pl.rol == 'P1':
                pl.payoff = 2 *(Constants.endowment_Receiver + self.sent_2)
            elif pl.rol == 'P2':
                pl.payoff = (Constants.endowment_Decider - self.sent_2) *( Constants.endowment_Receiver + self.sent_3)
            elif pl.rol == 'P3':
                pl.payoff = (Constants.endowment_Decider - self.sent_3) *( Constants.endowment_Receiver + self.sent_4)
            elif pl.rol == 'P4':
                pl.payoff = (Constants.endowment_Decider - self.sent_4) *( Constants.endowment_Receiver + self.sent_5)
            elif pl.rol == 'P5':
                pl.payoff = (Constants.endowment_Decider - self.sent_5) *( Constants.endowment_Receiver + self.sent_6)
            elif pl.rol == 'P6':
                pl.payoff = (Constants.endowment_Decider - self.sent_6) *( Constants.endowment_Receiver + self.sent_7)
            elif pl.rol == 'P7':
                pl.payoff = (Constants.endowment_Decider - self.sent_7) *( Constants.endowment_Receiver + self.sent_8)
            elif pl.rol == 'P8':
                pl.payoff = (Constants.endowment_Decider - self.sent_8) *( ( Constants.endowment_Receiver + self.sent_2) + ( Constants.endowment_Receiver + self.sent_3) + ( Constants.endowment_Receiver + self.sent_4) + ( Constants.endowment_Receiver + self.sent_5) + ( Constants.endowment_Receiver + self.sent_6)+ ( Constants.endowment_Receiver + self.sent_7) + ( Constants.endowment_Receiver + self.sent_8)) / 7



class Player(BasePlayer):
    color = models.StringField()
    overall_payoff = models.CurrencyField(initial=0)
    rol = models.StringField(initial=0)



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



