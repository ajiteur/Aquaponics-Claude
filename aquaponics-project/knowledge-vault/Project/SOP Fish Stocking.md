# SOP Fish Stocking

How to put new fish into a running unit or a new unit. Written by hand. Candidate steps ([[Project/Approvals/Approval Batch 061|Approval Batch 061]]). Each step names its truth; "gap" means no source was found. Not fish safety.

Asked by Ajit on 2026-12-09: "when fishes/plants are harvested or introduced are there SOP's in place?"

## Before the stocking day

1. **Start the biofilter first.** Cycle the unit without fish, or stock one tank only. (PRB_0004; BFS_0010; [[Learnings/Biofilter Start-up|Biofilter Start-up]])
2. **Check the equipment.** Make sure the water pump, air pump and heaters work. Fix all leaks. (PRB_0004)
3. **Buy from a tested hatchery.** Ask for TiLV tests (tilapia) or KHV tests (carp). (DIS_0007; DIS_0008)
4. **Quarantine the new fish.** Keep them in a separate tank for 30 days at about 25 °C. Check them every day. (FFP_0009)
5. **Use the correct size.** Stock grow-out tanks with fish of about 50 g or more. Do not put fry into a grow-out tank. (FST_0005; FST_0001)
6. **Stock one tank at a time.** In a running unit, fill only the tank that is due in the stagger plan. (FFP_0008; BFS_0004)
7. **Count the fish.** Stock as many fish as reach the tank density limit at market size. The year run gives the count. (model: `src/nitrogen_balance.py`; [[Learnings/Fish Life Stages|Fish Life Stages]])

## On the stocking day

8. **Test the pH** of the bag water and the tank water. (HSOP_0004)
9. **If the pH differs by more than 0.5,** hold the fish for at least 24 hours in a small aerated tank with their own water. Add tank water slowly over the day. (HSOP_0004)
10. **Float the closed bags** in the tank for at least 15 minutes. Do not open them yet. (HSOP_0004)
11. **Mix the water.** Add small amounts of tank water to the bag over at least 15 minutes. (HSOP_0004)
12. **Release the fish gently.** Check that they swim off. If they sink or swim weakly, see the card "New fish sink or swim weakly after stocking". (HSOP_0004; [[Learnings/Setup and Operation Problems|Setup and Operation Problems]])
13. **Write the stock record:** date, tank, number, total and mean weight, and the source of the fish. (FFP_0004)

## In the days after

14. **Feed the new fish lightly and test ammonia and nitrite every day** for a few days. (BFS_0004; BFS_0006)
15. **Feed by the feeding plan** from then on. ([[Learnings/Fish Feeding Schedule|Fish Feeding Schedule]])

## Gaps

- The temperature difference allowed between bag and tank, in °C (no number in the sources read).
- Whether to feed on the stocking day.

## Related Notes

- [[Project/SOP Fish Harvest|SOP Fish Harvest]]
- [[Learnings/Fish Farm Practice|Fish Farm Practice]]
- [[Project/Project|Project]]
