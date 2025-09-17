# Always restore open sites when qutebrowser is reopened.
c.auto_save.session = True
config.load_autoconfig()

# Foreground color of the URL in the statusbar on successful load (https).
c.colors.statusbar.url.success.https.fg = "#b8bb26"  # Gruvbox green

# Background color of unselected tabs.
c.colors.tabs.even.bg = "#3c3836"  # Gruvbox dark gray
c.colors.tabs.odd.bg = "#504945"   # Slightly lighter gray

# Foreground color of unselected tabs.
c.colors.tabs.even.fg = "#ebdbb2"  # Gruvbox fg (light beige)
c.colors.tabs.odd.fg = c.colors.tabs.even.fg

c.colors.tabs.selected.even.bg = c.colors.tabs.selected.odd.bg
c.colors.tabs.selected.even.bg = "#b8bb26"
c.colors.tabs.selected.odd.bg = "#b8bb26"
# The height of the completion, in px or as percentage of the window.
c.completion.height = "30%"

# Optionally, you might want consistency across other elements:
c.colors.statusbar.normal.bg = "#282828"   # Gruvbox darkest bg
c.colors.statusbar.normal.fg = "#ebdbb2"
c.colors.statusbar.command.bg = "#3c3836"
c.colors.statusbar.command.fg = "#ebdbb2"

c.colors.completion.fg = "#ebdbb2"
c.colors.completion.odd.bg = "#3c3836"
c.colors.completion.even.bg = "#504945"
c.colors.completion.match.fg = "#fabd2f"  # Gruvbox yellow highlight

# Hints (link hints / keyhints)
c.colors.hints.bg = "#fabd2f"
c.colors.hints.fg = "#282828"
c.colors.hints.match.fg = "#d79921"

# Messages
c.colors.messages.error.bg = "#cc241d"
c.colors.messages.warning.bg = "#d79921"
c.colors.messages.info.bg = "#458588"

# Completion menu
c.colors.completion.fg = "#ebdbb2"
c.colors.completion.category.bg = "#282828"
c.colors.completion.item.selected.bg = "#458588"
c.colors.completion.item.selected.fg = "#ebdbb2"

c.url.searchengines.update({
    "ddg": "https://duckduckgo.com/?q={}",
    "gh": "https://github.com/search?q={}",
    "yt": "https://www.youtube.com/results?search_query={}",
    "aw": "https://wiki.archlinux.org/index.php?search={}",
    "aur": "https://aur.archlinux.org/packages?O=0&K={}",
})

c.scrolling.bar = "never"

c.tabs.padding = {'top': 5, 'bottom': 5, 'left': 9, 'right': 9}
c.tabs.indicator.width = 0 # no tab indicators
c.tabs.width = '10%'

# dark mode setup
c.colors.webpage.darkmode.enabled = True
c.colors.webpage.darkmode.algorithm = 'lightness-cielab'
c.colors.webpage.darkmode.policy.images = 'never'
config.set('colors.webpage.darkmode.enabled', False, 'file://*')

# fonts
# c.fonts.default_family = []
c.fonts.default_size = '13pt'
# c.fonts.web.family.fixed = 'FiraCodeNerdFontMono-Regular'
# c.fonts.web.family.sans_serif = 'monospace'
# c.fonts.web.family.serif = 'monospace'
# c.fonts.web.family.standard = 'monospace'

c.downloads.location.directory = "~/Downloads"
c.downloads.remove_finished = 2000  # ms

config.set("colors.webpage.darkmode.enabled", True)

config.bind('tT', 'config-cycle tabs.position top left')
config.bind('M', 'hint links spawn mpv {hint-url}')
config.bind('j', 'scroll-px 0 100')
config.bind('k', 'scroll-px 0 -100')# dark mode setup

# Toggle dark mode algorithm as well
config.bind('<ctrl-shift-d>', 'config-cycle colors.webpage.darkmode.algorithm lightness-cielab rgb-hsl')

