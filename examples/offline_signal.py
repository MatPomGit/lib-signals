"""Synthetic offline consumer example; no hardware, files or network required."""

from dataclasses import asdict
import json

from lib_sig import ChannelDescriptor, SignalBlock, TimeAxis, moving_average


def snapshot(block: SignalBlock) -> dict:
    """Example-only JSON view; masked values are represented by null."""
    mask = block.mask or tuple((True,) * block.channel_count for _ in block.samples)
    return {
        "source_id": block.source_id,
        "channels": [asdict(channel) for channel in block.channels],
        "timebase": block.time_axis.timebase,
        "sampling_rate_hz": block.time_axis.sampling_rate_hz,
        "timestamps_s": [block.timestamp_at(i) for i in range(block.sample_count)],
        "mask": mask,
        "samples": [
            [value if valid else None for value, valid in zip(row, flags)]
            for row, flags in zip(block.samples, mask)
        ],
        "provenance": [asdict(record) for record in block.provenance],
    }


def main() -> None:
    raw = SignalBlock(
        samples=((2., 10.), (4., 20.), (float("nan"), 30.), (8., 40.), (10., 50.)),
        channels=(
            ChannelDescriptor("EEG", "uV", source_id="synthetic/eeg"),
            ChannelDescriptor("acceleration", "m/s^2", source_id="synthetic/imu"),
        ),
        time_axis=TimeAxis("regular", "synthetic-monotonic", start_s=1., sampling_rate_hz=4.),
        source_id="synthetic/offline",
        mask=((True, True), (True, True), (False, True), (True, True), (True, True)),
    )
    filtered = moving_average(raw, 2)
    print(json.dumps({"data_kind": "synthetic", "input": snapshot(raw),
                      "output": snapshot(filtered)}, allow_nan=False, sort_keys=True))


if __name__ == "__main__":
    main()
