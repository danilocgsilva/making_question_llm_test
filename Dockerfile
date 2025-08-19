FROM debian:bookworm-slim

RUN apt-get update
RUN apt-get upgrade -y
RUN apt-get install python3 python3-pip -y

## Pacotes para exercício 17
RUN pip3 install gradio --break-system-packages
RUN pip3 install transformers --break-system-packages
# RUN pip3 install skimage --break-system-packages
RUN pip3 install scikit-image --break-system-packages
RUN pip3 install torch --break-system-packages
RUN pip3 install torchvision --break-system-packages
RUN pip3 install flask --break-system-packages

CMD while : ; do sleep 1000; done