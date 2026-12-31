import pandas as pd

train = pd.read_csv(r'C:\Users\Heath Dingus\Desktop\security-alert-triage-agent\data\train.csv')
test = pd.read_csv(r'C:\Users\Heath Dingus\Desktop\security-alert-triage-agent\data\test.csv')

print(f'Shape of train set: {train.shape}\n\nShape of test set: {test.shape}\n')


train = train.drop(columns = 'id')
test = test.drop(columns = 'id')

train['service'] = train['service'].replace('-', 'unknown')
test['service'] = test['service'].replace('-', 'unknown')

features = [x for x in train.columns if x not in ('attack_cat', 'label')]
train = train.drop_duplicates(subset = features + ['label'])
print('Shape after removing duplicates:', train.shape)

train_keys = pd.util.hash_pandas_object(train[features], index = False)
test_keys = pd.util.hash_pandas_object(test[features], index = False)
train = train[train_keys.isin(test_keys)]
print('After removing overlap with test data:', train.shape)

train.to_csv('data/train_clean.csv', index = False)
test.to_csv('data/test_clean.csv', index = False)
print('Saved')