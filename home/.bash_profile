export GLFW_IM_MODULE=ibus

[ -r "$HOME/.profile" ] && . "$HOME/.profile"

case $- in
    *i*) [ -r "$HOME/.bashrc" ] && . "$HOME/.bashrc" ;;
esac
