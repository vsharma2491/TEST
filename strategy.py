import pandas as pd
import pandas_ta as ta

class SqueezeMomentumStrategy:
    """
    A strategy class that implements the Squeeze Momentum indicator.
    It generates trading signals based on the oscillator's value and direction.
    """
    def __init__(self, params):
        """
        Initializes the strategy with a given set of parameters.
        """
        self.params = params

    def generate_signals(self, data):
        """
        Calculates indicators and generates trading signals.
        """
        try:
            df = data.copy()

            # --- Calculate Squeeze Momentum Indicator ---
            bb_length = self.params.get('bb_length', 20)
            bb_std = self.params.get('bb_std', 2.0)
            kc_length = self.params.get('kc_length', 20)
            kc_std = self.params.get('kc_std', 1.5)

            squeeze = ta.squeeze(
                high=df['High'],
                low=df['Low'],
                close=df['Close'],
                bb_length=bb_length,
                bb_std=bb_std,
                kc_length=kc_length,
                kc_std=kc_std
            )

            # --- Generate Entry and Exit Signals ---
            # Dynamically generate the column name
            momentum_col = f'SQZ_{bb_length}_{bb_std}_{kc_length}_{kc_std}'
            df['momentum'] = squeeze[momentum_col]

            # Entry conditions
            long_cond = (df['momentum'] > 0) & (df['momentum'] > df['momentum'].shift(1))
            short_cond = (df['momentum'] < 0) & (df['momentum'] < df['momentum'].shift(1))

            df['long_entry_signal'] = long_cond
            df['short_entry_signal'] = short_cond

            # Exit conditions
            df['long_exit_signal'] = df['momentum'] < 0
            df['short_exit_signal'] = df['momentum'] > 0

            return df

        except Exception as e:
            print(f"Error generating signals: {e}")
            return pd.DataFrame()
