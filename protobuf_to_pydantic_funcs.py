"""مولّد تلقائياً — مكتبة protobuf_to_pydantic لـ APL.

مكتبة protobuf_to_pydantic للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية protobuf_to_pydantic، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PROTOBUF_TO_PYDANTIC_FUNCS = {
    "بروتوبوف_إلى_بيدانتيك_بلوجين_مي_أنواع_بروتوبوف_نوع_موديل": "protobuf_to_pydantic.plugin.my_types.ProtobufTypeModel",
    "بروتوبوف_إلى_بيدانتيك_تيمبلات_تيمبلات": "protobuf_to_pydantic.template.Template",
    "بروتوبوف_إلى_بيدانتيك_تيمبلات_تيمبلات_تيمبلات_بويلتين": "protobuf_to_pydantic.template.Template.template_builtin",
    "بروتوبوف_إلى_بيدانتيك_تيمبلات_تيمبلات_تيمبلات_لوكال": "protobuf_to_pydantic.template.Template.template_local",
    "بروتوبوف_إلى_بيدانتيك_تيمبلات_تيمبلات_تيمبلات_يمبورت": "protobuf_to_pydantic.template.Template.template_import",
    "بروتوبوف_إلى_بيدانتيك_تيمبلات_تيمبلات_تيمبلات_يمبورت_ينستانك": "protobuf_to_pydantic.template.Template.template_import_instance",
    "بروتوبوف_إلى_بيدانتيك_تيمبلات_تيمبلات_هاندل_تيمبلات_فار": "protobuf_to_pydantic.template.Template.handle_template_var",
    "بروتوبوف_إلى_بيدانتيك_جلب_ميساج_خيار_فروم_بروتو_ملف_جلب_ميساج_خيار_قاموس_فروم_بروتو_ملف": "protobuf_to_pydantic.get_message_option.from_proto_file.get_message_option_dict_from_proto_file",
    "بروتوبوف_إلى_بيدانتيك_جلب_ميساج_خيار_فروم_بي_ملف_جلب_ميساج_خيار_قاموس_فروم_بي_ملف": "protobuf_to_pydantic.get_message_option.from_pyi_file.get_message_option_dict_from_pyi_file",
    "بروتوبوف_إلى_بيدانتيك_جلب_ميساج_خيار_فروم_ميساج_خيار_أساس_بارس_فروم_ب_خيار": "protobuf_to_pydantic.get_message_option.from_message_option.base.ParseFromPbOption",
    "بروتوبوف_إلى_بيدانتيك_جلب_ميساج_خيار_فروم_ميساج_خيار_أساس_بارس_فروم_ب_خيار_بارس": "protobuf_to_pydantic.get_message_option.from_message_option.base.ParseFromPbOption.parse",
    "بروتوبوف_إلى_بيدانتيك_جلب_ميساج_خيار_فروم_ميساج_خيار_أساس_بارس_فروم_ب_خيار_جلب_ميساج_خيار_قاموس_فروم_ديسك": "protobuf_to_pydantic.get_message_option.from_message_option.base.ParseFromPbOption.get_message_option_dict_from_desc",
    "بروتوبوف_إلى_بيدانتيك_جلب_ميساج_خيار_فروم_ميساج_خيار_فروم_ب_2_ب_جلب_ميساج_خيار_قاموس_فروم_ميساج_ويث_ب_2_ب": "protobuf_to_pydantic.get_message_option.from_message_option.from_p2p.get_message_option_dict_from_message_with_p2p",
    "بروتوبوف_إلى_بيدانتيك_جلب_ميساج_خيار_فروم_ميساج_خيار_فروم_بجف_جلب_ميساج_خيار_قاموس_فروم_ميساج_ويث_بجف": "protobuf_to_pydantic.get_message_option.from_message_option.from_pgv.get_message_option_dict_from_message_with_pgv",
    "بروتوبوف_إلى_بيدانتيك_جلب_ميساج_خيار_وتيلس_رول_قاموس_هاندلير": "protobuf_to_pydantic.get_message_option.utils.rule_dict_handler",
    "بروتوبوف_إلى_بيدانتيك_جين_كود_P2C": "protobuf_to_pydantic.gen_code.P2C",
    "بروتوبوف_إلى_بيدانتيك_جين_كود_أساس_P_2_C": "protobuf_to_pydantic.gen_code.BaseP2C",
    "بروتوبوف_إلى_بيدانتيك_جين_كود_أساس_P_2_C_فورمات_كونتينت": "protobuf_to_pydantic.gen_code.BaseP2C.format_content",
    "بروتوبوف_إلى_بيدانتيك_جين_كود_أساس_فورمات_كونتينير": "protobuf_to_pydantic.gen_code.BaseFormatContainer",
    "بروتوبوف_إلى_بيدانتيك_جين_كود_أساس_فورمات_كونتينير_إلى_نص": "protobuf_to_pydantic.gen_code.BaseFormatContainer.to_text",
    "بروتوبوف_إلى_بيدانتيك_جين_كود_بيدانتيك_موديل_إلى_بي_كود": "protobuf_to_pydantic.gen_code.pydantic_model_to_py_code",
    "بروتوبوف_إلى_بيدانتيك_جين_كود_بيدانتيك_موديل_إلى_بي_ملف": "protobuf_to_pydantic.gen_code.pydantic_model_to_py_file",
    "بروتوبوف_إلى_بيدانتيك_جين_كود_فورمات_كونتينير": "protobuf_to_pydantic.gen_code.FormatContainer",
    "بروتوبوف_إلى_بيدانتيك_جين_كود_فورمات_كونتينير_إلى_نص": "protobuf_to_pydantic.gen_code.FormatContainer.to_text",
    "بروتوبوف_إلى_بيدانتيك_جين_موديل_M2P": "protobuf_to_pydantic.gen_model.M2P",
    "بروتوبوف_إلى_بيدانتيك_جين_موديل_M2P_جلب_موديل": "protobuf_to_pydantic.gen_model.M2P.get_model",
    "بروتوبوف_إلى_بيدانتيك_جين_موديل_M2P_جلب_نيستيد_ميساج_قاموس_حسب_ميساج": "protobuf_to_pydantic.gen_model.M2P.get_nested_message_dict_by_message",
    "بروتوبوف_إلى_بيدانتيك_جين_موديل_امسح_إنشاء_موديل_ذاكرة_مؤقتة": "protobuf_to_pydantic.gen_model.clear_create_model_cache",
    "بروتوبوف_إلى_بيدانتيك_جين_موديل_ريبلاك_ملف_اسم_إلى_كلاس_اسم": "protobuf_to_pydantic.gen_model.replace_file_name_to_class_name",
    "بروتوبوف_إلى_بيدانتيك_جين_موديل_فيلد_بيانات_كلاس": "protobuf_to_pydantic.gen_model.FieldDataClass",
    "بروتوبوف_إلى_بيدانتيك_جين_موديل_كود_ريف_موديل": "protobuf_to_pydantic.gen_model.CodeRefModel",
    "بروتوبوف_إلى_بيدانتيك_جين_موديل_كود_ريف_موديل_ضبط_إلى_موديل": "protobuf_to_pydantic.gen_model.CodeRefModel.set_to_model",
    "بروتوبوف_إلى_بيدانتيك_جين_موديل_كود_ريف_موديل_فروم_موديل": "protobuf_to_pydantic.gen_model.CodeRefModel.from_model",
    "بروتوبوف_إلى_بيدانتيك_جين_موديل_مسج_إلى_بيدانتيك_موديل": "protobuf_to_pydantic.gen_model.msg_to_pydantic_model",
    "بروتوبوف_إلى_بيدانتيك_فيلد_معلومات_رول_أنواع_جسون_إلى_قاموس": "protobuf_to_pydantic.field_info_rule.types.json_to_dict",
    "بروتوبوف_إلى_بيدانتيك_فيلد_معلومات_رول_أنواع_فيلد_معلومات_تيبيد_قاموس": "protobuf_to_pydantic.field_info_rule.types.FieldInfoTypedDict",
    "بروتوبوف_إلى_بيدانتيك_فيلد_معلومات_رول_أنواع_ميساج_خيار_تيبيد_قاموس": "protobuf_to_pydantic.field_info_rule.types.MessageOptionTypedDict",
    "بروتوبوف_إلى_بيدانتيك_فيلد_معلومات_رول_أنواع_واحد_من_تيبيد_قاموس": "protobuf_to_pydantic.field_info_rule.types.OneOfTypedDict",
    "بروتوبوف_إلى_بيدانتيك_فيلد_معلومات_رول_أنواع_وس_واحد_من_تيبيد_قاموس": "protobuf_to_pydantic.field_info_rule.types.UseOneOfTypedDict",
    "بروتوبوف_إلى_بيدانتيك_فيلد_معلومات_رول_بروتوبوف_خيار_إلى_فيلد_معلومات_أساس_أساس_بروتوبوف_خيار_إلى_فيلد_معلومات": "protobuf_to_pydantic.field_info_rule.protobuf_option_to_field_info.base.BaseProtobufOptionToFieldInfo",
    "بروتوبوف_إلى_بيدانتيك_فيلد_معلومات_رول_بروتوبوف_خيار_إلى_فيلد_معلومات_أساس_أساس_بروتوبوف_خيار_إلى_فيلد_معلومات_رول_قيمة_إلى_فيلد_قيمة_هاندلير": "protobuf_to_pydantic.field_info_rule.protobuf_option_to_field_info.base.BaseProtobufOptionToFieldInfo.rule_value_to_field_value_handler",
    "بروتوبوف_إلى_بيدانتيك_فيلد_معلومات_رول_بروتوبوف_خيار_إلى_فيلد_معلومات_أساس_أساس_بروتوبوف_خيار_إلى_فيلد_معلومات_سوب_قيمة_هاندلير": "protobuf_to_pydantic.field_info_rule.protobuf_option_to_field_info.base.BaseProtobufOptionToFieldInfo.sub_value_handler",
    "بروتوبوف_إلى_بيدانتيك_فيلد_معلومات_رول_بروتوبوف_خيار_إلى_فيلد_معلومات_أساس_أساس_بروتوبوف_خيار_إلى_فيلد_معلومات_سوب_نوع_اسم_هاندلير": "protobuf_to_pydantic.field_info_rule.protobuf_option_to_field_info.base.BaseProtobufOptionToFieldInfo.sub_type_name_handler",
    "بروتوبوف_إلى_بيدانتيك_فيلد_معلومات_رول_بروتوبوف_خيار_إلى_فيلد_معلومات_أساس_أساس_بروتوبوف_خيار_إلى_فيلد_معلومات_قيمة_نوع_كونفيرسيون_هاندلير": "protobuf_to_pydantic.field_info_rule.protobuf_option_to_field_info.base.BaseProtobufOptionToFieldInfo.value_type_conversion_handler",
    "بروتوبوف_إلى_بيدانتيك_فيلد_معلومات_رول_بروتوبوف_خيار_إلى_فيلد_معلومات_أساس_جلب_كون_نوع_فونك_فروم_نوع_اسم": "protobuf_to_pydantic.field_info_rule.protobuf_option_to_field_info.base.get_con_type_func_from_type_name",
    "بروتوبوف_إلى_بيدانتيك_فيلد_معلومات_رول_بروتوبوف_خيار_إلى_فيلد_معلومات_أنواع_هوست_اسم_نص": "protobuf_to_pydantic.field_info_rule.protobuf_option_to_field_info.types.HostNameStr",
    "بروتوبوف_إلى_بيدانتيك_فيلد_معلومات_رول_بروتوبوف_خيار_إلى_فيلد_معلومات_أنواع_هوست_اسم_نص_فاليدات": "protobuf_to_pydantic.field_info_rule.protobuf_option_to_field_info.types.HostNameStr.validate",
    "بروتوبوف_إلى_بيدانتيك_فيلد_معلومات_رول_بروتوبوف_خيار_إلى_فيلد_معلومات_أنواع_وري_ريف_نص": "protobuf_to_pydantic.field_info_rule.protobuf_option_to_field_info.types.UriRefStr",
    "بروتوبوف_إلى_بيدانتيك_فيلد_معلومات_رول_بروتوبوف_خيار_إلى_فيلد_معلومات_أنواع_وري_ريف_نص_فاليدات": "protobuf_to_pydantic.field_info_rule.protobuf_option_to_field_info.types.UriRefStr.validate",
    "بروتوبوف_إلى_بيدانتيك_فيلد_معلومات_رول_بروتوبوف_خيار_إلى_فيلد_معلومات_ديسك_بروتوبوف_خيار_إلى_فيلد_معلومات_ويث_فيلد_ديسك": "protobuf_to_pydantic.field_info_rule.protobuf_option_to_field_info.desc.ProtobufOptionToFieldInfoWithFieldDesc",
    "بروتوبوف_إلى_بيدانتيك_فيلد_معلومات_رول_بروتوبوف_خيار_إلى_فيلد_معلومات_ديسك_بروتوبوف_خيار_إلى_فيلد_معلومات_ويث_فيلد_ديسك_جلب_رول_اسم_قائمة": "protobuf_to_pydantic.field_info_rule.protobuf_option_to_field_info.desc.ProtobufOptionToFieldInfoWithFieldDesc.get_rule_name_list",
    "بروتوبوف_إلى_بيدانتيك_فيلد_معلومات_رول_بروتوبوف_خيار_إلى_فيلد_معلومات_ديسك_بروتوبوف_خيار_إلى_فيلد_معلومات_ويث_فيلد_ديسك_جلب_رول_قاموس": "protobuf_to_pydantic.field_info_rule.protobuf_option_to_field_info.desc.ProtobufOptionToFieldInfoWithFieldDesc.get_rule_dict",
    "بروتوبوف_إلى_بيدانتيك_فيلد_معلومات_رول_بروتوبوف_خيار_إلى_فيلد_معلومات_ديسك_بروتوبوف_خيار_إلى_فيلد_معلومات_ويث_فيلد_ديسك_رول_قيمة_إلى_فيلد_قيمة_هاندلير": "protobuf_to_pydantic.field_info_rule.protobuf_option_to_field_info.desc.ProtobufOptionToFieldInfoWithFieldDesc.rule_value_to_field_value_handler",
    "بروتوبوف_إلى_بيدانتيك_فيلد_معلومات_رول_بروتوبوف_خيار_إلى_فيلد_معلومات_ديسك_بروتوبوف_خيار_إلى_فيلد_معلومات_ويث_فيلد_ديسك_سوب_قيمة_هاندلير": "protobuf_to_pydantic.field_info_rule.protobuf_option_to_field_info.desc.ProtobufOptionToFieldInfoWithFieldDesc.sub_value_handler",
    "بروتوبوف_إلى_بيدانتيك_فيلد_معلومات_رول_بروتوبوف_خيار_إلى_فيلد_معلومات_ديسك_بروتوبوف_خيار_إلى_فيلد_معلومات_ويث_فيلد_ديسك_سوب_نوع_اسم_هاندلير": "protobuf_to_pydantic.field_info_rule.protobuf_option_to_field_info.desc.ProtobufOptionToFieldInfoWithFieldDesc.sub_type_name_handler",
    "بروتوبوف_إلى_بيدانتيك_فيلد_معلومات_رول_بروتوبوف_خيار_إلى_فيلد_معلومات_ديسك_جين_فيلد_معلومات_قاموس_فروم_فيلد_ديسك": "protobuf_to_pydantic.field_info_rule.protobuf_option_to_field_info.desc.gen_field_info_dict_from_field_desc",
    "بروتوبوف_إلى_بيدانتيك_فيلد_معلومات_رول_بروتوبوف_خيار_إلى_فيلد_معلومات_كومينت_بروتوبوف_خيار_إلى_فيلد_معلومات_ويث_كومينت_قاموس": "protobuf_to_pydantic.field_info_rule.protobuf_option_to_field_info.comment.ProtobufOptionToFieldInfoWithCommentDict",
    "بروتوبوف_إلى_بيدانتيك_فيلد_معلومات_رول_بروتوبوف_خيار_إلى_فيلد_معلومات_كومينت_بروتوبوف_خيار_إلى_فيلد_معلومات_ويث_كومينت_قاموس_رول_قيمة_إلى_فيلد_قيمة_هاندلير": "protobuf_to_pydantic.field_info_rule.protobuf_option_to_field_info.comment.ProtobufOptionToFieldInfoWithCommentDict.rule_value_to_field_value_handler",
    "بروتوبوف_إلى_بيدانتيك_فيلد_معلومات_رول_بروتوبوف_خيار_إلى_فيلد_معلومات_كومينت_بروتوبوف_خيار_إلى_فيلد_معلومات_ويث_كومينت_قاموس_سوب_قيمة_هاندلير": "protobuf_to_pydantic.field_info_rule.protobuf_option_to_field_info.comment.ProtobufOptionToFieldInfoWithCommentDict.sub_value_handler",
    "بروتوبوف_إلى_بيدانتيك_فيلد_معلومات_رول_بروتوبوف_خيار_إلى_فيلد_معلومات_كومينت_بروتوبوف_خيار_إلى_فيلد_معلومات_ويث_كومينت_قاموس_سوب_نوع_اسم_هاندلير": "protobuf_to_pydantic.field_info_rule.protobuf_option_to_field_info.comment.ProtobufOptionToFieldInfoWithCommentDict.sub_type_name_handler",
    "بروتوبوف_إلى_بيدانتيك_فيلد_معلومات_رول_بروتوبوف_خيار_إلى_فيلد_معلومات_كومينت_بروتوبوف_خيار_إلى_فيلد_معلومات_ويث_كومينت_قاموس_قيمة_نوع_كونفيرسيون_هاندلير": "protobuf_to_pydantic.field_info_rule.protobuf_option_to_field_info.comment.ProtobufOptionToFieldInfoWithCommentDict.value_type_conversion_handler",
    "بروتوبوف_إلى_بيدانتيك_فيلد_معلومات_رول_بروتوبوف_خيار_إلى_فيلد_معلومات_كومينت_جين_فيلد_رول_معلومات_قاموس_فروم_فيلد_كومينت_قاموس": "protobuf_to_pydantic.field_info_rule.protobuf_option_to_field_info.comment.gen_field_rule_info_dict_from_field_comment_dict",
    "بروتوبوف_إلى_بيدانتيك_فيلد_معلومات_رول_فيلد_معلومات_بارام_فيلد_معلومات_بارام_قاموس_ميجراتيون_ف_2_هاندلير": "protobuf_to_pydantic.field_info_rule.field_info_param.field_info_param_dict_migration_v2_handler",
    "بروتوبوف_إلى_بيدانتيك_فيلد_معلومات_رول_فيلد_معلومات_بارام_فيلد_معلومات_بارام_قاموس_هاندل": "protobuf_to_pydantic.field_info_rule.field_info_param.field_info_param_dict_handle",
    "بروتوبوف_إلى_بيدانتيك_فيلد_معلومات_رول_فيلد_معلومات_بارام_فيلد_معلومات_بارام_موديل": "protobuf_to_pydantic.field_info_rule.field_info_param.FieldInfoParamModel",
    "بروتوبوف_إلى_بيدانتيك_فيلد_معلومات_رول_فيلد_معلومات_بارام_فيلد_معلومات_بارام_موديل_إلى_قاموس": "protobuf_to_pydantic.field_info_rule.field_info_param.FieldInfoParamModel.to_dict",
    "بروتوبوف_إلى_بيدانتيك_كلي_ب_2_ب_كلي": "protobuf_to_pydantic.cli.p2p_cli",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_رول_أي_نوت_ين_فاليداتور": "protobuf_to_pydantic.customer_validator.rule.any_not_in_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_رول_أي_ين_فاليداتور": "protobuf_to_pydantic.customer_validator.rule.any_in_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_رول_إلى_تاريخ_ووقت": "protobuf_to_pydantic.customer_validator.rule.to_datetime",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_رول_إلى_تيميستامب": "protobuf_to_pydantic.customer_validator.rule.to_timestamp",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_رول_بريفيكس_فاليداتور": "protobuf_to_pydantic.customer_validator.rule.prefix_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_رول_تشيك_واحد_من": "protobuf_to_pydantic.customer_validator.rule.check_one_of",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_رول_تيميستامب_جت_فاليداتور": "protobuf_to_pydantic.customer_validator.rule.timestamp_gt_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_رول_تيميستامب_جت_نو_فاليداتور": "protobuf_to_pydantic.customer_validator.rule.timestamp_gt_now_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_رول_تيميستامب_جي_فاليداتور": "protobuf_to_pydantic.customer_validator.rule.timestamp_ge_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_رول_تيميستامب_كونست_فاليداتور": "protobuf_to_pydantic.customer_validator.rule.timestamp_const_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_رول_تيميستامب_لت_فاليداتور": "protobuf_to_pydantic.customer_validator.rule.timestamp_lt_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_رول_تيميستامب_لت_نو_فاليداتور": "protobuf_to_pydantic.customer_validator.rule.timestamp_lt_now_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_رول_تيميستامب_لي_فاليداتور": "protobuf_to_pydantic.customer_validator.rule.timestamp_le_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_رول_تيميستامب_نوت_ين_فاليداتور": "protobuf_to_pydantic.customer_validator.rule.timestamp_not_in_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_رول_تيميستامب_ويثين_فاليداتور": "protobuf_to_pydantic.customer_validator.rule.timestamp_within_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_رول_تيميستامب_ين_فاليداتور": "protobuf_to_pydantic.customer_validator.rule.timestamp_in_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_رول_دوراتيون_جت_فاليداتور": "protobuf_to_pydantic.customer_validator.rule.duration_gt_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_رول_دوراتيون_جي_فاليداتور": "protobuf_to_pydantic.customer_validator.rule.duration_ge_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_رول_دوراتيون_كونست_فاليداتور": "protobuf_to_pydantic.customer_validator.rule.duration_const_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_رول_دوراتيون_لت_فاليداتور": "protobuf_to_pydantic.customer_validator.rule.duration_lt_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_رول_دوراتيون_لي_فاليداتور": "protobuf_to_pydantic.customer_validator.rule.duration_le_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_رول_دوراتيون_نوت_ين_فاليداتور": "protobuf_to_pydantic.customer_validator.rule.duration_not_in_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_رول_دوراتيون_ين_فاليداتور": "protobuf_to_pydantic.customer_validator.rule.duration_in_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_رول_سوفيكس_فاليداتور": "protobuf_to_pydantic.customer_validator.rule.suffix_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_رول_ضبط_نو_افتراضي_فاكتوري": "protobuf_to_pydantic.customer_validator.rule.set_now_default_factory",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_رول_طبّق_أدنى_أزواج_فاليداتور": "protobuf_to_pydantic.customer_validator.rule.map_min_pairs_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_رول_طبّق_أقصى_أزواج_فاليداتور": "protobuf_to_pydantic.customer_validator.rule.map_max_pairs_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_رول_طول_فاليداتور": "protobuf_to_pydantic.customer_validator.rule.len_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_رول_نوت_يحتوي_فاليداتور": "protobuf_to_pydantic.customer_validator.rule.not_contains_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_رول_نوت_ين_فاليداتور": "protobuf_to_pydantic.customer_validator.rule.not_in_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_رول_يحتوي_فاليداتور": "protobuf_to_pydantic.customer_validator.rule.contains_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_رول_ين_فاليداتور": "protobuf_to_pydantic.customer_validator.rule.in_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_ف_2_أي_نوت_ين_فاليداتور": "protobuf_to_pydantic.customer_validator.v2.any_not_in_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_ف_2_أي_ين_فاليداتور": "protobuf_to_pydantic.customer_validator.v2.any_in_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_ف_2_بريفيكس_فاليداتور": "protobuf_to_pydantic.customer_validator.v2.prefix_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_ف_2_تشيك_واحد_من": "protobuf_to_pydantic.customer_validator.v2.check_one_of",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_ف_2_تيميستامب_جت_فاليداتور": "protobuf_to_pydantic.customer_validator.v2.timestamp_gt_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_ف_2_تيميستامب_جت_نو_فاليداتور": "protobuf_to_pydantic.customer_validator.v2.timestamp_gt_now_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_ف_2_تيميستامب_جي_فاليداتور": "protobuf_to_pydantic.customer_validator.v2.timestamp_ge_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_ف_2_تيميستامب_كونست_فاليداتور": "protobuf_to_pydantic.customer_validator.v2.timestamp_const_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_ف_2_تيميستامب_لت_فاليداتور": "protobuf_to_pydantic.customer_validator.v2.timestamp_lt_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_ف_2_تيميستامب_لت_نو_فاليداتور": "protobuf_to_pydantic.customer_validator.v2.timestamp_lt_now_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_ف_2_تيميستامب_لي_فاليداتور": "protobuf_to_pydantic.customer_validator.v2.timestamp_le_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_ف_2_تيميستامب_نوت_ين_فاليداتور": "protobuf_to_pydantic.customer_validator.v2.timestamp_not_in_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_ف_2_تيميستامب_ويثين_فاليداتور": "protobuf_to_pydantic.customer_validator.v2.timestamp_within_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_ف_2_تيميستامب_ين_فاليداتور": "protobuf_to_pydantic.customer_validator.v2.timestamp_in_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_ف_2_دوراتيون_جت_فاليداتور": "protobuf_to_pydantic.customer_validator.v2.duration_gt_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_ف_2_دوراتيون_جي_فاليداتور": "protobuf_to_pydantic.customer_validator.v2.duration_ge_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_ف_2_دوراتيون_كونست_فاليداتور": "protobuf_to_pydantic.customer_validator.v2.duration_const_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_ف_2_دوراتيون_لت_فاليداتور": "protobuf_to_pydantic.customer_validator.v2.duration_lt_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_ف_2_دوراتيون_لي_فاليداتور": "protobuf_to_pydantic.customer_validator.v2.duration_le_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_ف_2_دوراتيون_نوت_ين_فاليداتور": "protobuf_to_pydantic.customer_validator.v2.duration_not_in_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_ف_2_دوراتيون_ين_فاليداتور": "protobuf_to_pydantic.customer_validator.v2.duration_in_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_ف_2_سوفيكس_فاليداتور": "protobuf_to_pydantic.customer_validator.v2.suffix_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_ف_2_ضبط_نو_افتراضي_فاكتوري": "protobuf_to_pydantic.customer_validator.v2.set_now_default_factory",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_ف_2_طبّق_أدنى_أزواج_فاليداتور": "protobuf_to_pydantic.customer_validator.v2.map_min_pairs_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_ف_2_طبّق_أقصى_أزواج_فاليداتور": "protobuf_to_pydantic.customer_validator.v2.map_max_pairs_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_ف_2_طول_فاليداتور": "protobuf_to_pydantic.customer_validator.v2.len_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_ف_2_نوت_يحتوي_فاليداتور": "protobuf_to_pydantic.customer_validator.v2.not_contains_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_ف_2_نوت_ين_فاليداتور": "protobuf_to_pydantic.customer_validator.v2.not_in_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_ف_2_يحتوي_فاليداتور": "protobuf_to_pydantic.customer_validator.v2.contains_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_فاليداتور_ف_2_ين_فاليداتور": "protobuf_to_pydantic.customer_validator.v2.in_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_كون_نوع_ف_2_ت_جت": "protobuf_to_pydantic.customer_con_type.v2.t_gt",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_كون_نوع_ف_2_ت_جي": "protobuf_to_pydantic.customer_con_type.v2.t_ge",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_كون_نوع_ف_2_ت_لت": "protobuf_to_pydantic.customer_con_type.v2.t_lt",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_كون_نوع_ف_2_ت_لي": "protobuf_to_pydantic.customer_con_type.v2.t_le",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_كون_نوع_ف_2_ت_نوت_ين": "protobuf_to_pydantic.customer_con_type.v2.t_not_in",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_كون_نوع_ف_2_ت_ين": "protobuf_to_pydantic.customer_con_type.v2.t_in",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_كون_نوع_ف_2_جت_نو": "protobuf_to_pydantic.customer_con_type.v2.gt_now",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_كون_نوع_ف_2_جلب_وريجين_كود": "protobuf_to_pydantic.customer_con_type.v2.get_origin_code",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_كون_نوع_ف_2_ضبط_يجنور_بارام_قيمة_تز": "protobuf_to_pydantic.customer_con_type.v2.set_ignore_param_value_tz",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_كون_نوع_ف_2_كونبيتيس": "protobuf_to_pydantic.customer_con_type.v2.conbytes",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_كون_نوع_ف_2_كونتيميديلتا": "protobuf_to_pydantic.customer_con_type.v2.contimedelta",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_كون_نوع_ف_2_كونتيميستامب": "protobuf_to_pydantic.customer_con_type.v2.contimestamp",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_كون_نوع_ف_2_كونست": "protobuf_to_pydantic.customer_con_type.v2.const",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_كون_نوع_ف_2_كونستر": "protobuf_to_pydantic.customer_con_type.v2.constr",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_كون_نوع_ف_2_كونفلوت": "protobuf_to_pydantic.customer_con_type.v2.confloat",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_كون_نوع_ف_2_كونليست": "protobuf_to_pydantic.customer_con_type.v2.conlist",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_كون_نوع_ف_2_كونينت": "protobuf_to_pydantic.customer_con_type.v2.conint",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_كون_نوع_ف_2_لت_نو": "protobuf_to_pydantic.customer_con_type.v2.lt_now",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_كون_نوع_ف_2_نوت_ين": "protobuf_to_pydantic.customer_con_type.v2.not_in",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_كون_نوع_ف_2_ويثين": "protobuf_to_pydantic.customer_con_type.v2.within",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_كون_نوع_ف_2_يجنور_تز_فاليداتور": "protobuf_to_pydantic.customer_con_type.v2.ignore_tz_validator",
    "بروتوبوف_إلى_بيدانتيك_كوستومير_كون_نوع_ف_2_ين": "protobuf_to_pydantic.customer_con_type.v2.in_",
    "بروتوبوف_إلى_بيدانتيك_كونتريب_بروتو_بارسير_بارس": "protobuf_to_pydantic.contrib.proto_parser.parse",
    "بروتوبوف_إلى_بيدانتيك_كونتريب_بروتو_بارسير_بارس_فروم_ملف": "protobuf_to_pydantic.contrib.proto_parser.parse_from_file",
    "بروتوبوف_إلى_بيدانتيك_كونتريب_بروتو_بارسير_بروتو_ترانسفورمير": "protobuf_to_pydantic.contrib.proto_parser.ProtoTransformer",
    "بروتوبوف_إلى_بيدانتيك_كونتريب_بروتو_بارسير_بروتو_ترانسفورمير_ربك": "protobuf_to_pydantic.contrib.proto_parser.ProtoTransformer.rpc",
    "بروتوبوف_إلى_بيدانتيك_كونتريب_بروتو_بارسير_بروتو_ترانسفورمير_ريبيتيدفيلد": "protobuf_to_pydantic.contrib.proto_parser.ProtoTransformer.repeatedfield",
    "بروتوبوف_إلى_بيدانتيك_كونتريب_بروتو_بارسير_بروتو_ترانسفورمير_سيرفيك": "protobuf_to_pydantic.contrib.proto_parser.ProtoTransformer.service",
    "بروتوبوف_إلى_بيدانتيك_كونتريب_بروتو_بارسير_بروتو_ترانسفورمير_فيلد": "protobuf_to_pydantic.contrib.proto_parser.ProtoTransformer.field",
    "بروتوبوف_إلى_بيدانتيك_كونتريب_بروتو_بارسير_بروتو_ترانسفورمير_كومينتس": "protobuf_to_pydantic.contrib.proto_parser.ProtoTransformer.comments",
    "بروتوبوف_إلى_بيدانتيك_كونتريب_بروتو_بارسير_بروتو_ترانسفورمير_مابفيلد": "protobuf_to_pydantic.contrib.proto_parser.ProtoTransformer.mapfield",
    "بروتوبوف_إلى_بيدانتيك_كونتريب_بروتو_بارسير_بروتو_ترانسفورمير_ميساج": "protobuf_to_pydantic.contrib.proto_parser.ProtoTransformer.message",
    "بروتوبوف_إلى_بيدانتيك_كونتريب_بروتو_بارسير_بروتو_ترانسفورمير_ميساجيبودي": "protobuf_to_pydantic.contrib.proto_parser.ProtoTransformer.messagebody",
    "بروتوبوف_إلى_بيدانتيك_كونتريب_بروتو_بارسير_بروتو_ترانسفورمير_وبتيونالفيلد": "protobuf_to_pydantic.contrib.proto_parser.ProtoTransformer.optionalfield",
    "بروتوبوف_إلى_بيدانتيك_كونتريب_بروتو_بارسير_بروتو_ترانسفورمير_ونيوف": "protobuf_to_pydantic.contrib.proto_parser.ProtoTransformer.oneof",
    "بروتوبوف_إلى_بيدانتيك_كونتريب_بروتو_بارسير_بروتو_ترانسفورمير_ونيوفيلد": "protobuf_to_pydantic.contrib.proto_parser.ProtoTransformer.oneoffield",
    "بروتوبوف_إلى_بيدانتيك_كونتريب_بروتو_بارسير_بروتو_ترانسفورمير_ينوم": "protobuf_to_pydantic.contrib.proto_parser.ProtoTransformer.enum",
    "بروتوبوف_إلى_بيدانتيك_كونتريب_بروتو_بارسير_بروتو_ترانسفورمير_ينومبودي": "protobuf_to_pydantic.contrib.proto_parser.ProtoTransformer.enumbody",
    "بروتوبوف_إلى_بيدانتيك_كونتريب_بروتو_بارسير_بروتو_ملف": "protobuf_to_pydantic.contrib.proto_parser.ProtoFile",
    "بروتوبوف_إلى_بيدانتيك_كونتريب_بروتو_بارسير_ربك_فونك": "protobuf_to_pydantic.contrib.proto_parser.RpcFunc",
    "بروتوبوف_إلى_بيدانتيك_كونتريب_بروتو_بارسير_سيرفيك": "protobuf_to_pydantic.contrib.proto_parser.Service",
    "بروتوبوف_إلى_بيدانتيك_كونتريب_بروتو_بارسير_سيرياليز_2_جسون": "protobuf_to_pydantic.contrib.proto_parser.serialize2json",
    "بروتوبوف_إلى_بيدانتيك_كونتريب_بروتو_بارسير_سيرياليز_2_جسون_فروم_ملف": "protobuf_to_pydantic.contrib.proto_parser.serialize2json_from_file",
    "بروتوبوف_إلى_بيدانتيك_كونتريب_بروتو_بارسير_فيلد": "protobuf_to_pydantic.contrib.proto_parser.Field",
    "بروتوبوف_إلى_بيدانتيك_كونتريب_بروتو_بارسير_كومينت": "protobuf_to_pydantic.contrib.proto_parser.Comment",
    "بروتوبوف_إلى_بيدانتيك_كونتريب_بروتو_بارسير_ميساج": "protobuf_to_pydantic.contrib.proto_parser.Message",
    "بروتوبوف_إلى_بيدانتيك_كونتريب_بروتو_بارسير_واحد_من_فيلد": "protobuf_to_pydantic.contrib.proto_parser.OneOfField",
    "بروتوبوف_إلى_بيدانتيك_كونتريب_بروتو_بارسير_ينوم": "protobuf_to_pydantic.contrib.proto_parser.Enum",
    "بروتوبوف_إلى_بيدانتيك_وتيل_إنشاء_بيدانتيك_موديل": "protobuf_to_pydantic.util.create_pydantic_model",
    "بروتوبوف_إلى_بيدانتيك_وتيل_بيدانتيك_الو_فاليداتيون_فيلد_هاندلير": "protobuf_to_pydantic.util.pydantic_allow_validation_field_handler",
    "بروتوبوف_إلى_بيدانتيك_وتيل_تشيك_قاموس_واحد_من": "protobuf_to_pydantic.util.check_dict_one_of",
    "بروتوبوف_إلى_بيدانتيك_وتيل_جلب_بيبروجيكت_كونتينت": "protobuf_to_pydantic.util.get_pyproject_content",
    "بروتوبوف_إلى_بيدانتيك_وتيل_جلب_قاموس_فروم_كومينت": "protobuf_to_pydantic.util.get_dict_from_comment",
    "بروتوبوف_إلى_بيدانتيك_وتيل_ريبلاك_بروتوبوف_نوع_إلى_بيثون_نوع": "protobuf_to_pydantic.util.replace_protobuf_type_to_python_type",
    "بروتوبوف_إلى_بيدانتيك_وتيل_فرق_زمني": "protobuf_to_pydantic.util.Timedelta",
    "بروتوبوف_إلى_بيدانتيك_وتيل_فرق_زمني_فاليدات": "protobuf_to_pydantic.util.Timedelta.validate",
    "بروتوبوف_إلى_بيدانتيك_وتيل_فورمات_كونتينت": "protobuf_to_pydantic.util.format_content",
    "بروتوبوف_إلى_بيدانتيك_وتيل_كاميل_إلى_سناك": "protobuf_to_pydantic.util.camel_to_snake",
    "بروتوبوف_إلى_بيدانتيك_وتيل_وس_وركير_دير_ين_كتكس": "protobuf_to_pydantic.util.use_worker_dir_in_ctx",
    "بروتوبوف_إلى_بيدانتيك_يكسيبتيونس_ويتينج_إلى_كومبليت_استثناء": "protobuf_to_pydantic.exceptions.WaitingToCompleteException",
}

PROTOBUF_TO_PYDANTIC_CONSTS = {
    "بروتوبوف_إلى_بيدانتيك_جلب_ميساج_خيار_فروم_بروتو_ملف_TYPE_تشيكينج": "protobuf_to_pydantic.get_message_option.from_proto_file.TYPE_CHECKING",
    "بروتوبوف_إلى_بيدانتيك_جلب_ميساج_خيار_فروم_بي_ملف_TYPE_تشيكينج": "protobuf_to_pydantic.get_message_option.from_pyi_file.TYPE_CHECKING",
    "بروتوبوف_إلى_بيدانتيك_جلب_ميساج_خيار_وتيلس_TYPE_تشيكينج": "protobuf_to_pydantic.get_message_option.utils.TYPE_CHECKING",
    "بروتوبوف_إلى_بيدانتيك_جين_موديل_SKIP_RULE_ميساج_سوفيكس": "protobuf_to_pydantic.gen_model.SKIP_RULE_MESSAGE_SUFFIX",
    "بروتوبوف_إلى_بيدانتيك_جين_موديل_TYPE_تشيكينج": "protobuf_to_pydantic.gen_model.TYPE_CHECKING",
    "بروتوبوف_إلى_بيدانتيك_فيلد_معلومات_رول_بروتوبوف_خيار_إلى_فيلد_معلومات_أنواع_TYPE_تشيكينج": "protobuf_to_pydantic.field_info_rule.protobuf_option_to_field_info.types.TYPE_CHECKING",
    "بروتوبوف_إلى_بيدانتيك_كونتريب_بروتو_بارسير_BNF": "protobuf_to_pydantic.contrib.proto_parser.BNF",
    "بروتوبوف_إلى_بيدانتيك_وتيل_TYPE_تشيكينج": "protobuf_to_pydantic.util.TYPE_CHECKING",
}

IMPORT_MODULES = ['protobuf_to_pydantic', 'protobuf_to_pydantic.cli', 'protobuf_to_pydantic.contrib.proto_parser', 'protobuf_to_pydantic.customer_con_type.v2', 'protobuf_to_pydantic.customer_validator.rule', 'protobuf_to_pydantic.customer_validator.v2', 'protobuf_to_pydantic.exceptions', 'protobuf_to_pydantic.field_info_rule.field_info_param', 'protobuf_to_pydantic.field_info_rule.protobuf_option_to_field_info.base', 'protobuf_to_pydantic.field_info_rule.protobuf_option_to_field_info.comment', 'protobuf_to_pydantic.field_info_rule.protobuf_option_to_field_info.desc', 'protobuf_to_pydantic.field_info_rule.protobuf_option_to_field_info.types', 'protobuf_to_pydantic.field_info_rule.types', 'protobuf_to_pydantic.gen_code', 'protobuf_to_pydantic.gen_model', 'protobuf_to_pydantic.get_message_option.from_message_option.base', 'protobuf_to_pydantic.get_message_option.from_message_option.from_p2p', 'protobuf_to_pydantic.get_message_option.from_message_option.from_pgv', 'protobuf_to_pydantic.get_message_option.from_proto_file', 'protobuf_to_pydantic.get_message_option.from_pyi_file', 'protobuf_to_pydantic.get_message_option.utils', 'protobuf_to_pydantic.plugin.my_types', 'protobuf_to_pydantic.template', 'protobuf_to_pydantic.util']
IMPORT_CHECK = r"(?<![\w.])(?:protobuf_to_pydantic)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PROTOBUF_TO_PYDANTIC_HELP = [
    "# protobuf_to_pydantic - مكتبة protobuf_to_pydantic للغة APL",
]

_PROTOBUF_TO_PYDANTIC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _protobuf_to_pydantic_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PROTOBUF_TO_PYDANTIC_CONSTS:
        return PROTOBUF_TO_PYDANTIC_CONSTS[word]
    if word in PROTOBUF_TO_PYDANTIC_FUNCS:
        return PROTOBUF_TO_PYDANTIC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PROTOBUF_TO_PYDANTIC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PROTOBUF_TO_PYDANTIC_TOKEN.sub(_protobuf_to_pydantic_replace, text)
