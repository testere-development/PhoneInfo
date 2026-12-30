
# Number info
import phonenumbers as ph
from phonenumbers import geocoder,carrier

class number:
    def __init__(self,num) -> None:
        self.num=ph.parse(num,None)

    def region(self):return str(geocoder.description_for_number(self.num, "en"))

    def code(self):return str(self.num.country_code)

    def isReal(self):return str(True if ph.is_valid_number(self.num) and ph.is_possible_number(self.num) else False)

    def operator(self):return str(carrier.name_for_number(self.num, "en"))


# user intaerface
from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt

console=Console()

table=Table(title="Number Analayzer", border_style="cyan")
table.add_column("Country",style="cyan")
table.add_column("Code",style="white")
table.add_column("Operator",style="green")
table.add_column("IsReal",style="bold yellow")

# user input
num=number(Prompt.ask("[bold cyan]☎ Enter Phone[/bold cyan] [dim](+country code)[/dim]"))

table.add_row(num.region(),num.code(),num.operator(),num.isReal())

console.print(table)

