from dataclasses import dataclass

@dataclass(frozen=True)
class WordForms:
    one: str
    few: str
    many: str
    
DAY = WordForms(
    one="день",
    few="дня", 
    many="дней"
    )
REP = WordForms(
    one="повтор", 
    few="повтора", 
    many="повторов"
    )

def plural (count: int, forms: WordForms) -> str:
    if 11 <= count % 100 <=14:
        return forms.many

    last_digit = count % 10

    if last_digit == 1:
        return forms.one
    elif 2 <= last_digit <= 4:
        return forms.few
    else: 
        return forms.many
