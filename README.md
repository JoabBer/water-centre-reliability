# Water Centre Reliability

Monte Carlo comparison of transformer capacity redundancy for a proposed 12 MW data centre with a 10 MW IT load. The model assigns 5 MW of IT load capacity to each available unit and uses two units to serve the full modeled IT load.

## Component failure and repair

```mermaid
stateDiagram-v2
    state "State 0 · Available" as Up
    state "State 1 · Under repair" as Down
    Up --> Down: Failure rate λ
    Down --> Up: Repair rate μ
```

| Parameter | Value | Where it enters the simulation |
| --- | --- | --- |
| Failure rate (λ) | 0.0059 per operating year | `RATE` converts this to failures per operating hour. The exponential time to failure has mean `1 / RATE`, about 1.48 million operating hours. |
| Mean time to repair (MTTR) | 297.4 hours | `REPAIR` is the mean of the exponential time to repair. It also sets the stationary starting probability of being down. |
| Repair rate (μ) | 0.00336 per hour under repair | The reciprocal of MTTR. NumPy samples the repair time using the mean in hours. |
| Simulation duration | 100,000 years at 8,760 hours per year | The same sampled unit histories are reused across configurations. |

## System states

The numbered system states count available units. Each unit failure steps left and each repair steps right. Configurations with two, three, or four installed units have maximum state numbers of 2, 3, or 4, respectively.

```mermaid
stateDiagram-v2
    state "0 available · 0 MW" as S0
    state "1 available · 5 MW" as S1
    state "2 available · 10 MW" as S2
    state "3 available · 10 MW" as S3
    state "4 available · 10 MW" as S4
    S0 --> S1: Repair
    S1 --> S0: Failure
    S1 --> S2: Repair
    S2 --> S1: Failure
    S2 --> S3: Repair
    S3 --> S2: Failure
    S3 --> S4: Repair
    S4 --> S3: Failure
```

States 0 and 1 count toward downtime because the full 10 MW IT load cannot be served. The model assumes independent failures and repairs, interchangeable capacity, and immediate use of available capacity. It compares capacity redundancy. Separate distribution paths, switching failures, and common-cause failures are outside the model.

## Run the simulation

```sh
python -m pip install numpy
python water_centre_mc.py
```

The output reports simulated outage years, downtime in hours per year, full-load availability, expected energy not served in MWh per year, and an analytical downtime estimate. The analytical estimate remains positive for the three- and four-unit cases even when the simulation observes zero outages.
