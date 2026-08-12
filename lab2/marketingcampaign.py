import pandas as pd
from sklearn.preprocessing import LabelEncoder


def label_encoder():
    df = pd.read_excel(
        "Lab Session Data.xlsx",
        sheet_name="marketing_campaign"
    )

    encoder = LabelEncoder()

    df["Education_Label_Encoded"] = encoder.fit_transform(
        df["Education"]
    )

    df["Marital_Status_Label_Encoded"] = encoder.fit_transform(
        df["Marital_Status"]
    )

    return df


def manual_encoder():
    df = pd.read_excel(
        "Lab Session Data.xlsx",
        sheet_name="marketing_campaign"
    )

    education_values = sorted(df["Education"].unique())
    marital_values = sorted(df["Marital_Status"].unique())

    education_mapping = {}

    for index, category in enumerate(education_values):
        education_mapping[category] = index

    marital_mapping = {}

    for index, category in enumerate(marital_values):
        marital_mapping[category] = index

    df["Education_Manual_Encoded"] = df["Education"].map(
        education_mapping
    )

    df["Marital_Status_Manual_Encoded"] = df[
        "Marital_Status"
    ].map(marital_mapping)

    return df, education_mapping, marital_mapping


def main():
    label_encoded_df = label_encoder()

    manual_encoded_df, education_mapping, marital_mapping = (
        manual_encoder()
    )

    label_encoded_df["Education_Manual_Encoded"] = (
        manual_encoded_df["Education_Manual_Encoded"]
    )   

    label_encoded_df["Marital_Status_Manual_Encoded"] = (
        manual_encoded_df["Marital_Status_Manual_Encoded"]
    )

    label_encoded_df.to_excel(
        "Encoded Marketing Campaign.xlsx",
        sheet_name="marketing_campaign",
        index=False
    )

    print("Education Mapping:", education_mapping)
    print("Marital Status Mapping:", marital_mapping)
    print("Excel sheet updated successfully!")


main()