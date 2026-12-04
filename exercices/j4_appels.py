from outils import moyenne, compter_par, lire_score


def main() -> None:
    assert moyenne([1, 2, 4]) == 2.33
    assert compter_par(["a", "b", "a"]) == {"a": 2, "b": 1}
    assert lire_score("0.8") == 0.8
    for mauvais in ["abc", "1.5", "-0.1"]:
        try:
            lire_score(mauvais)
        except ValueError as e:
            print(f"Rejeté : {mauvais!r} ({e})")
        else:
            raise AssertionError(f"{mauvais!r} aurait dû être rejeté")
    try:
        moyenne([])
    except ValueError:
        print("Liste vide rejetée")
    else:
        raise AssertionError("moyenne([]) aurait dû lever ValueError")
    print("J4 OK")


if __name__ == "__main__":
    main()