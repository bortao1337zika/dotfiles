if status is-interactive
    # Commands to run in interactive sessions can go here
end

function mpvbg
    setsid mpv $argv >/dev/null 2>&1 &
end


# Disable the greeting message
set fish_greeting
