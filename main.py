from app.ui import create_app


REPAS = []


def main():
    app = create_app(REPAS)
    app.mainloop()


if __name__ == "__main__":
    main()