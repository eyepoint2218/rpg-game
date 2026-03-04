import random
from dataclasses import dataclass


@dataclass
class Character:
    name: str
    hp: int
    min_attack: int
    max_attack: int

    def is_alive(self) -> bool:
        return self.hp > 0

    def attack(self, other: "Character") -> int:
        damage = random.randint(self.min_attack, self.max_attack)
        other.hp = max(other.hp - damage, 0)
        return damage


def ask_player_name() -> str:
    name = input("플레이어 이름을 입력하세요: ").strip()
    return name or "용사"


def create_monster() -> Character:
    monsters = [
        Character("슬라임", hp=30, min_attack=4, max_attack=8),
        Character("고블린", hp=40, min_attack=5, max_attack=10),
        Character("오크", hp=55, min_attack=7, max_attack=12),
    ]
    return random.choice(monsters)


def run_battle(player: Character, monster: Character) -> None:
    turn = 1
    print("\n=== 전투 시작 ===")
    print(f"{player.name} VS {monster.name}\n")

    while player.is_alive() and monster.is_alive():
        print(f"--- 턴 {turn} ---")

        input("엔터를 누르면 공격합니다... ")
        player_damage = player.attack(monster)
        print(f"{player.name}의 공격! {monster.name}에게 {player_damage} 데미지!")
        print(f"{monster.name} HP: {monster.hp}")

        if not monster.is_alive():
            print(f"\n{monster.name}을(를) 쓰러뜨렸습니다! 승리!")
            break

        monster_damage = monster.attack(player)
        print(f"{monster.name}의 반격! {player.name}에게 {monster_damage} 데미지!")
        print(f"{player.name} HP: {player.hp}\n")

        if not player.is_alive():
            print(f"{player.name}이(가) 쓰러졌습니다... 패배!")
            break

        turn += 1


def main() -> None:
    random.seed()
    print("텍스트 RPG - 턴제 전투")
    print("플레이어와 몬스터가 번갈아 공격합니다.\n")

    player_name = ask_player_name()
    player = Character(player_name, hp=60, min_attack=8, max_attack=14)
    monster = create_monster()

    run_battle(player, monster)
    print("\n게임 종료")


if __name__ == "__main__":
    main()
