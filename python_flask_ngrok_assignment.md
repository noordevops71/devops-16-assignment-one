# Python Flask Web Application with ngrok

## Assignment Learning Outcomes

After completing this assignment, students should understand how to run
a Python web application locally, how localhost works, the difference
between localhost, private IP, and public IP, how port forwarding and
tunneling work, how ngrok exposes local services to the internet, and
how to troubleshoot basic application issues.

------------------------------------------------------------------------

## 1. Run a Python Web Application Locally

A Python web application can run on your local computer using Flask.

Install Flask inside the activated virtual environment:

``` bash
pip install flask
```

Create an `app.py` file:

``` python
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Welcome to My Python Web Application!</h1>"

@app.route("/about")
def about():
    return """
    <h1>About This Application</h1>
    <p>This application is built using Python and Flask.</p>
    """

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
```

Run the application:

``` bash
python app.py
```

Open the homepage at `http://localhost:5000` and the About page at
`http://localhost:5000/about`.

The computer acts as the web server, while the browser acts as the
client.

> **Development safety:** Flask's built-in server and interactive
> debugger are intended for development. Do not expose `debug=True` to
> the public internet.

## 2. Understand Localhost

`localhost` refers to the same computer on which the application is
running.

The default IPv4 loopback address is `127.0.0.1`.

For example:

``` text
http://127.0.0.1:5000
```

When a browser accesses this address, it communicates with a service on
the same computer. Other devices cannot use your `127.0.0.1` address to
reach your computer.

## 3. Difference Between Localhost, Private IP, and Public IP

  -----------------------------------------------------------------------
  Address type            Example                 Purpose
  ----------------------- ----------------------- -----------------------
  Localhost / loopback    `127.0.0.1`             Access services on the
                                                  same computer

  Private IP              `192.168.1.100`         Communicate within a
                                                  private network, such
                                                  as a home or office LAN

  Public IP               `203.0.113.10`          Internet-routable
                                                  address assigned to a
                                                  network or device
  -----------------------------------------------------------------------

The examples above are illustrative; your actual addresses will be
different.

### Find the private IP address on Windows

Open Command Prompt and run:

``` cmd
ipconfig
```

Find the `IPv4 Address` under the active Wi-Fi or Ethernet adapter.

To let other devices on the same LAN access the Flask application,
configure Flask to listen on all network interfaces:

``` python
app.run(host="0.0.0.0", port=5000, debug=False)
```

Then another device on the same network can try:

``` text
http://YOUR-PRIVATE-IP:5000
```

Replace `YOUR-PRIVATE-IP` with the IPv4 address shown by `ipconfig`. The
Windows firewall must allow the connection. Keep Flask's debug mode
disabled.

## 4. Understand Ports, Port Forwarding, and Tunneling

A port identifies a service or application endpoint on a computer.

For this assignment, `127.0.0.1:5000` means the local computer's
loopback address and port 5000, where Flask is listening.

**Port forwarding** directs traffic arriving at a network device or host
to a particular destination address and port.

**Tunneling** carries network traffic through an established connection
between endpoints. A tunneling service can make a local service
reachable through a public endpoint without requiring a traditional
inbound router port-forwarding rule.

## 5. Expose the Flask Application Using ngrok

ngrok creates a public endpoint and forwards incoming requests through
its tunnel to the local Flask application.

### Configure ngrok

1.  Create an account at [ngrok](https://dashboard.ngrok.com/signup).
2.  Download ngrok for Windows from the [official download
    page](https://ngrok.com/download).
3.  Install or extract the ngrok executable.
4.  Copy the authentication token from the [ngrok
    dashboard](https://dashboard.ngrok.com/get-started/your-authtoken).
5.  Configure the token:

``` bash
ngrok config add-authtoken YOUR_AUTH_TOKEN
```

Replace the placeholder with your own token. Never share the token or
commit it to a public repository.

Verify the installation and configuration:

``` bash
ngrok version
ngrok config check
```

### Start Flask and the tunnel

Open two terminal windows.

**Terminal 1 --- Start Flask:**

``` cmd
cd /d E:\python-project
venv\Scripts\activate
python app.py
```

For a tunnel on the same computer, Flask can listen on `127.0.0.1` with
debug mode disabled:

``` python
app.run(host="127.0.0.1", port=5000, debug=False)
```

**Terminal 2 --- Start ngrok:**

``` bash
ngrok http 5000
```

ngrok displays a public forwarding URL, for example:

``` text
https://outreach-march-sprung.ngrok-free.dev/
```

Use the actual URL shown in your ngrok terminal. Test both routes:

``` text
https://outreach-march-sprung.ngrok-free.dev/
https://outreach-march-sprung.ngrok-free.dev/about
```

Share the URL with another person and ask them to test it from a
different device or network.

### How the request travels

``` text
Internet user
     |
     v
Public ngrok HTTPS endpoint
     |
     v
ngrok cloud service
     |
     v
ngrok agent on your computer
     |
     v
Flask application at 127.0.0.1:5000
```

The ngrok agent maintains an outbound connection to ngrok. Requests
received at the public endpoint are forwarded through that connection to
the local application.

## 6. Test and Troubleshoot the Application

### Test A: Stop Flask while ngrok remains running

1.  Keep the ngrok terminal running.
2.  Stop Flask by pressing `Ctrl+C` in the Flask terminal.
3.  Open or refresh the public ngrok URL.

**Expected result:** The application cannot respond because the local
service is stopped. Depending on the situation, ngrok may show a
`502 Bad Gateway` response or another connection error.

Restart Flask and refresh the public URL. The application should become
available again.

### Test B: Stop ngrok while Flask remains running

1.  Keep Flask running.
2.  Stop ngrok by pressing `Ctrl+C` in the ngrok terminal.
3.  Open the previous public URL.

**Expected result:** The old public tunnel is no longer available,
although Flask is still accessible locally.

Restart the tunnel:

``` bash
ngrok http 5000
```

Use the forwarding URL shown in the new ngrok session.

### Does the public URL change after restarting ngrok?

It depends on the domain assigned to your ngrok account and tunnel
configuration.

-   A randomly assigned URL may change when a new tunnel is started.
-   A configured static or reserved domain can remain the same across
    sessions.

For this assignment, the URL
`https://outreach-march-sprung.ngrok-free.dev/` remained the same after
restarting the tunnel. This is consistent with using a persistent
developer domain.

### Troubleshooting table

  -----------------------------------------------------------------------
  Problem                 Possible cause          What to check
  ----------------------- ----------------------- -----------------------
  Localhost does not open Flask is stopped or     Start Flask and check
                          using another port      terminal output

  Port 5000 is already in Another process is      Identify and stop the
  use                     using the port          conflicting process, or
                                                  choose another port

  ngrok reports           Local Flask service is  Confirm Flask is
  `502 Bad Gateway`       unavailable             running on port 5000

  Public URL is           ngrok tunnel is stopped Restart
  unavailable                                     `ngrok http 5000`

  Old URL no longer works A new temporary domain  Use the current
                          was assigned            forwarding URL

  Another device cannot   Firewall, Wi-Fi         Check LAN connection,
  access the private IP   isolation, or binding   firewall rules, and
                          issue                   Flask host binding

  ngrok authentication    Token is missing or     Check the ngrok
  fails                   incorrect               configuration and
                                                  account token
  -----------------------------------------------------------------------

## 7. Key Differences at a Glance

  ----------------------------------------------------------------------------------------------
  Feature           Localhost          Private IP             ngrok public URL
  ----------------- ------------------ ---------------------- ----------------------------------
  Example           `127.0.0.1:5000`   `192.168.1.100:5000`   `https://outreach-march-sprung.ngrok-free.dev/`

  Access from same  Yes                Yes                    Yes, while tunnel is active
  computer                                                    

  Access from same  No, not via        Yes, if configured and Yes
  LAN               another device's   allowed                
                    loopback                                  

  Access from       No                 Usually no, without    Yes, while tunnel and app are
  another network                      VPN or routing         running

  Requires ngrok    No                 No                     Yes
  ----------------------------------------------------------------------------------------------

A public IP and an ngrok public URL are not the same thing. A public IP
is an internet-routable network address. An ngrok URL is a public
service endpoint that forwards traffic through an ngrok tunnel to a
local service.

## 8. Final Assignment Checklist

-   [ ] Verified Python installation.
-   [ ] Verified pip installation.
-   [ ] Created a dedicated project directory.
-   [ ] Created and activated a virtual environment.
-   [ ] Installed Flask.
-   [ ] Created the Flask homepage (`/`).
-   [ ] Created the About endpoint (`/about`).
-   [ ] Configured Flask to use port `5000`.
-   [ ] Ran the application locally.
-   [ ] Tested the application using `localhost`.
-   [ ] Found the machine's private IPv4 address using `ipconfig`.
-   [ ] Tested access using the private IP, where applicable.
-   [ ] Created an ngrok account and installed ngrok.
-   [ ] Configured and verified the ngrok authentication token.
-   [ ] Started an ngrok tunnel targeting port `5000`.
-   [ ] Tested the public forwarding URL and both endpoints.
-   [ ] Shared the public URL and tested it from another device or
    network.
-   [ ] Stopped and restarted Flask to observe the effect.
-   [ ] Stopped and restarted ngrok to observe the effect.
-   [ ] Checked whether the public URL changed.


# Python Flask Web Application Deployment Using ngrok

## Assignment Overview

This project demonstrates how to create and run a Python Flask web application locally and expose it to the internet using ngrok.

## Technologies Used

- Python 3
- Flask
- pip
- Virtual Environment (venv)
- ngrok
- Windows 10

## Project Screenshots

### Screenshot 0 – Python Environment Setup

![Screenshot 0](screenshots/Screenshot_0.png)

### Screenshot 1 – Ipconfig

![Screenshot 1](screenshots/Screenshot_1.png)

### Screenshot 2 – Ngrok

![Screenshot 2](screenshots/Screenshot_2.png)

### Screenshot 3 – Localhost About

![Screenshot 3](screenshots/Screenshot_3.png)

### Screenshot 4 – Ngrok Accouont

![Screenshot 4](screenshots/Screenshot_4.png)

### Screenshot 5 – Ngrok Set Auth Token

![Screenshot 5](screenshots/Screenshot_5.png)

### Screenshot 6 – Running on IP

![Screenshot 6](screenshots/Screenshot_6.png)

### Screenshot 7 – ngrok Public Tunnel

![Screenshot 7](screenshots/Screenshot_7.png)

### Screenshot 8 – Public Application Access

![Screenshot 8](screenshots/Screenshot_8.png)

### Screenshot 9 – Testing and Troubleshooting

## Persistent ngrok Public URL

After stopping and restarting the ngrok tunnel, I observed that my public URL remained unchanged.

This is because ngrok assigned a persistent developer domain to my account, allowing me to reuse the same public URL across different tunnel sessions.

**Official Documentation:** [ngrok Domains](https://ngrok.com/docs/universal-gateway/domains/)

![Screenshot 9](screenshots/Screenshot_9.png)

## Learning Outcomes

After completing this assignment, I learned:

1. How to run a Python web application locally.
2. How localhost works.
3. The difference between localhost, private IP, and public IP.
4. How ports and network tunneling work.
5. How ngrok exposes local applications to the internet.
6. How to perform basic application troubleshooting.





## 9. Conclusion

This assignment provides practical experience with Python web
application development and basic networking. It demonstrates how to run
a Flask application locally, understand localhost and IP addressing, use
ports, expose a local service through an ngrok tunnel, and troubleshoot
common availability problems.

These concepts are useful foundations for later DevOps tasks such as
deploying applications to cloud virtual machines, configuring Nginx as a
reverse proxy, and diagnosing network connectivity.

## Official References

-   [Python documentation](https://docs.python.org/3/)
-   [Flask documentation](https://flask.palletsprojects.com/)
-   [ngrok documentation](https://ngrok.com/docs/)
-   [ngrok downloads](https://ngrok.com/download)
-   [ngrok authentication
    token](https://dashboard.ngrok.com/get-started/your-authtoken)
