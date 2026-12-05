# The Work of Salvation Desktop Theme

Jesus is Lord. This Windows 11 theme is a daily reminder of that truth. It includes 15 AI-generated Christian wallpapers at 1672 × 941 pixels with quotations from the public-domain [World English Bible](https://ebible.org/engwebp/). Some quotations are excerpts.

Using an iPhone? See the [iPhone edition](./iPhone) for 15 portrait wallpapers and Photo Shuffle setup.

## Install the desktop theme

1. [Download the theme pack](./The%20Work%20of%20Salvation%20-%20WEB.deskthemepack?raw=true) and double-click it in File Explorer.
2. Under **Settings → Personalization → Background**, check that **Slideshow** is selected, the interval is **30 minutes**, and **Shuffle the picture order** is on. The pack uses **Fit** to keep the verse text in view.
3. The pack requests dark mode and a gold accent. If Windows keeps your current colors, open **Settings → Personalization → Colors**, select **Dark**, and set a manual custom accent of **#D4AF37**.

## Set up the lock screen

1. [Download the wallpaper ZIP](./WEB%20Wallpapers.zip?raw=true) and extract it to a folder you want to keep. You can also browse the [individual wallpapers](./DesktopBackground).
2. Open **Settings → Personalization → Lock screen**, select **Slideshow**, and browse to the extracted folder.
3. Press **Win + L** to check it. Windows manages lock-screen rotation separately from the desktop interval and shuffle settings.

## Build the theme pack

On Windows with Python 3 installed, run `python build-theme.py` from the repository folder. The script uses Windows Cabinet Maker and saves the verified package to `dist/`.

When GitHub Actions is available, a manually triggered workflow can run the same command on a Windows runner and upload the resulting `.deskthemepack` as an artifact.

## License

The project uses [CC0 1.0 Universal](./LICENSE). The [World English Bible text](https://ebible.org/study/content/texts/engwebp/about.html) is already in the public domain.
