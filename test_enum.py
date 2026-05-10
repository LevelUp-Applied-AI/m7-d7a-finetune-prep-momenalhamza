from transformers import TrainingArguments
args = TrainingArguments(output_dir="tmp", eval_strategy="epoch", save_strategy="epoch")
print(type(args.eval_strategy), repr(args.eval_strategy))
args.eval_strategy = "epoch"
print(type(args.eval_strategy), repr(args.eval_strategy))
