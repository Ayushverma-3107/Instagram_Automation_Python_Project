# Instagram Automation Python Project

A simple Python script to automate Instagram activities using the `instabot` library.

## Features

- 🔐 Instagram Login
- 👤 Follow users
- ❤️ Like posts
- 💬 Comment on posts

## Prerequisites

- Python 3.6+
- pip package manager

## Installation

1. Clone this repository:
```
bash
git clone <repository-url>
cd Instagram_Automation_Python_Project
```

2. Install the required dependencies:
```
bash
pip install instabot dotenv
```

## Configuration

1. Create a `.env` file in the project root directory:
```
env
xyz=your_instagram_username
1234=your_instagram_password
```

> ⚠️ **Security Note**: Never commit your `.env` file to version control. Add it to `.gitignore`.

## Usage

Run the automation script:
```
bash
python app.py
```

## Current Automation Actions

The script performs the following actions:
- Logs into Instagram
- Follows the user `github`
- Likes 2 latest posts from `github`
- Comments "Nice post 👍" on 1 post from `github`

## Customization

Modify `app.py` to customize the automation:

```
python
# Change the target user
bot.follow("username")
bot.like_user("username", amount=5)
bot.comment_user("username", amount=2, comment_text="Your comment")
```

## Disclaimer

⚠️ **Important**: 
- Use this script responsibly and in accordance with Instagram's Terms of Service
- Excessive automation may lead to account restrictions or bans
- This project is for educational purposes only

## License

MIT License
