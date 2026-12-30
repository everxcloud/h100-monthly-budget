# H100 monthly budget, December 2026

**What an NVIDIA H100 costs per month when you rent it by the hour, from 176 hours (a working month) to 730 hours (24/7), with the price list it is built on and a 30-line calculator.**
On 28 December 2026 an H100 SXM 80 GB on EverXCloud Premium is listed at **$6.51 per GPU-hour**, so a GPU running 24/7 for a month is **4,752 USD** and a GPU used 8 hours a day on 22 working days is **1,146 USD**. The H100 PCIe is listed at $3.45 on 30 December (2,517 USD for 730 hours; it was $2.97 on 28 December). The same hours at the other public on-demand prices we read on 22 December 2026 cost 3,203 to 5,888 USD.

Prices move every week. Every row in `prices.csv` carries the time it was read and its source page, so you can check it before you plan a budget on it.

Price right now: [H100 SXM 80GB card page](https://everxcloud.ai/en/gpu/h100-sxm-80gb?utm_source=github&utm_medium=social&utm_campaign=h100_2612) ($6.51 Premium on 30 December), [H100 PCIe card page](https://everxcloud.ai/en/gpu/h100-pcie-80gb?utm_source=github&utm_medium=social&utm_campaign=h100_2612), [H100 price per hour](https://everxcloud.ai/en/guides/h100-price-per-hour?utm_source=github&utm_medium=social&utm_campaign=h100_2612) and [all live GPU rental prices](https://everxcloud.ai/en/pricing?utm_source=github&utm_medium=social&utm_campaign=h100_2612)

## Why a monthly sheet and not a price per hour

The hourly price is what providers compare on. Your finance team asks a different question: *what is the bill at the end of the month?* The answer depends far more on **how many hours the GPU is really busy** than on a few cents per hour:

- A training run that keeps a GPU busy around the clock: 730 hours a month.
- A team that fine-tunes and evaluates during the working day: about 176 hours (8 h x 22 days).
- An inference endpoint for an internal tool that is idle at night and at weekends: often less than 200 hours if you stop it when nobody uses it.

Paying for 730 hours when you use 176 multiplies the bill by four. Choosing the provider that is 20 % cheaper per hour does not make up for that. Per-hour rental with per-minute billing only pays off if you stop what you do not use.

## The table (one H100 80 GB, on-demand, USD)

| Provider | Offer | $/GPU-hour | 176 h (8 h x 22 days) | 730 h (24/7) | Read (UTC) |
|---|---|---:|---:|---:|---|
| EverXCloud | H100 PCIe, Premium | 3.45 | 607 | 2,517 | 2026-12-30 (page price) |
| EverXCloud | H100 SXM, Premium | 6.51 | 1,146 | 4,752 | 2026-12-28 09:25 |
| RunPod | H100 SXM | 4.39 | 773 | 3,203 | 2026-12-22 23:01 |
| Nebius | H100 (HGX) | 4.50 | 792 | 3,283 | 2026-12-22 23:01 |
| Lambda | H100 SXM, 8x instance | 4.59 | 808 | 3,349 | 2026-12-22 23:01 |
| Lambda | H100 SXM, 1x instance | 4.89 | 861 | 3,568 | 2026-12-22 23:01 |
| CoreWeave | 8-GPU instance / 8 | 8.07 | 1,420 | 5,888 | 2026-12-22 23:01 |

Notes on the rows:

- CoreWeave publishes an 8-GPU instance price; the row divides it by 8. You cannot rent one GPU at that price.
- Lambda shows two prices, for 1 GPU and for an 8-GPU instance.
- EverXCloud has two catalogues, named separately on purpose. **Premium** is capacity from data-center partners at a fixed listed price (the H100 rows above). **Marketplace** is GPUs listed by independent hosts at their own price; on 23 December there is no H100 on the Marketplace, so no Marketplace H100 price is given here.

## Do you need an H100 at all?

An H100 is the default answer for "I need 80 GB and fast tensor cores". It is not always the least expensive answer for the job. Same 730 hours, other GPUs listed on EverXCloud on 30 December 2026 (21:39 UTC):

| GPU | Memory | Catalogue | $/GPU-hour | 730 h | When it is the better buy |
|---|---:|---|---:|---:|---|
| RTX PRO 6000 Blackwell | 96 GB | Marketplace | 1.77 | 1,292 | Inference and fine-tuning that fit in 96 GB on one card |
| RTX PRO 6000 Blackwell | 96 GB | Premium | 2.41 | 1,759 | Same, from a data-center partner |
| H200 NVL | 141 GB | Premium | 2.75 | 2,008 | Models or KV cache that do not fit in 80 GB |
| H200 | 141 GB | Premium | 7.80 | 5,694 | 141 GB with SXM bandwidth |
| B300 | 288 GB | Premium (1-GPU server) | 13.66 | 9,972 | 288 GB of Blackwell Ultra on one card, for the largest models |

The point is not that one GPU wins. It is that **memory decides first**: work out what your model needs (weights + KV cache + activations), then take the lowest-priced GPU that holds it with margin. Our [VRAM calculator](https://github.com/everxcloud/gpu-vram-calculator) does the first half.

## Use the calculator

```bash
git clone https://github.com/everxcloud/h100-monthly-budget
cd h100-monthly-budget

# one H100, 24/7 for a month
python3 budget.py --gpu H100 --hours-per-day 24 --days 30.4

# a working month: 8 hours a day, 22 days
python3 budget.py --gpu H100 --hours-per-day 8 --days 22

# 8 GPUs for a one-week training run, every GPU in the file
python3 budget.py --gpus 8 --hours-per-day 24 --days 7
```

Output of the second command:

```
176 GPU-hours (1 GPU x 8.0 h x 22.0 days)
EverXCloud  H100 PCIe                    Premium on-demand      $ 3.45/h  $      607
RunPod      H100 SXM                     on-demand              $ 4.39/h  $      773
...
```

The 8-GPU, one-week run is 1,344 GPU-hours: 8,749 USD at $6.51 an hour (the H100 SXM list price; a 4-GPU server is $7.54 per GPU, 10,134 USD) against 5,900 USD at $4.39 an hour.

## Four rules that cut the bill more than the price list

1. **Stop the instance when the job ends.** A notebook left open over a weekend is 60 hours, about 391 USD on one H100 at $6.51.
2. **Keep data on storage, not on the GPU instance.** Then stopping costs you nothing but a restart.
3. **Measure the job on one GPU for an hour before booking eight.** Real throughput beats spec sheets.
4. **Check memory before speed.** A job that does not fit forces you onto two GPUs and doubles the hourly cost; a job that fits easily may run on a cheaper card.

## Files

| File | What it is |
|---|---|
| `prices.csv` | Provider, GPU, memory, offer, USD per GPU-hour, time read, source URL |
| `budget.py` | Monthly cost for N GPUs x hours per day x days, sorted by price |

## Method and limits

- Public on-demand prices only, per GPU-hour, before tax. No spot or reserved prices, no negotiated discounts, no storage or network charges.
- EverXCloud prices are read from the public price feed (the pricing.json feed of EverXCloud) on 2026-12-28 09:25 UTC. Other providers are read on their public pricing pages on 2026-12-22 23:01 UTC.
- A price that changes after the read time is not reflected. Open the source before you commit to a budget.

To try an H100 for the price of a test run: [current H100 and other GPU prices on EverXCloud](https://everxcloud.ai/en/guides/understand-gpu-rental-costs?utm_source=github&utm_medium=parasite&utm_campaign=ps-h100-prix-decembre). New accounts get $5 of free GPU credit after a card check (nothing is charged).

Zachary Astruc, EverXCloud

## License

Data and code: CC BY 4.0. Cite "EverXCloud, H100 monthly budget, December 2026".
