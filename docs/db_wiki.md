# Database Wiki

This document serves as the source of truth for the database schema.

## Table: Bill_Payment_Req
  Table: Bill_Payment_Req
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - amount (VARCHAR(255)) NULL
    - auth_1 (VARCHAR(255)) NULL
    - auth_2 (VARCHAR(255)) NULL
    - auth_3 (VARCHAR(255)) NULL
    - biller_id (VARCHAR(255)) NULL
    - business_entity_id (VARCHAR(255)) NULL
    - business_id (VARCHAR(255)) NULL
    - date_time (VARCHAR(255)) NULL
    - description (VARCHAR(255)) NULL
    - from_entity_id (VARCHAR(255)) NULL
    - product_id (VARCHAR(255)) NULL
    - to_entity_id (VARCHAR(255)) NULL
    - txn_id (VARCHAR(255)) NULL
    - txn_origin (VARCHAR(255)) NULL
    - txn_type (VARCHAR(255)) NULL
    - yapcode (INTEGER) NULL

## Table: Bill_Payment_Res
  Table: Bill_Payment_Res
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - checksum (VARCHAR(255)) NULL
    - customer_id (VARCHAR(255)) NULL
    - error_code (VARCHAR(255)) NULL
    - error_message (VARCHAR(255)) NULL
    - filler_1 (VARCHAR(255)) NULL
    - filler_2 (VARCHAR(255)) NULL
    - filler_3 (VARCHAR(255)) NULL
    - message_id (VARCHAR(255)) NULL
    - payment_status (VARCHAR(255)) NULL
    - reason (VARCHAR(255)) NULL
    - source_id (VARCHAR(255)) NULL
    - status (VARCHAR(255)) NULL
    - status_code (VARCHAR(255)) NULL
    - date_time (VARCHAR(255)) NULL
    - trace_id (VARCHAR(255)) NULL
    - txn_id (VARCHAR(255)) NULL
    - user_id (VARCHAR(255)) NULL
    - valid (VARCHAR(255)) NULL

## Table: CreateLoanPendingReq_transactions
  Table: CreateLoanPendingReq_transactions
    - pkey (BIGINT) NOT NULL
    - CreateLoanPendingReq_pkey (BIGINT) NOT NULL
    - amount (DOUBLE) NULL
    - extTxnId (VARCHAR(255)) NULL
    - FOREIGN KEY (CreateLoanPendingReq_pkey) REFERENCES create_loan_pending_requests(pkey)

## Table: Jri_Auth
  Table: Jri_Auth
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - auth_key (VARCHAR(255)) NULL
    - corporate_id (VARCHAR(255)) NULL
    - email_id (VARCHAR(255)) NULL
    - password (VARCHAR(255)) NULL
    - security_key (VARCHAR(255)) NULL
    - status (VARCHAR(255)) NULL

## Table: Jri_Prepaid_Req
  Table: Jri_Prepaid_Req
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - Amount (VARCHAR(255)) NULL
    - Business_Entity_Id (VARCHAR(255)) NULL
    - Comment (VARCHAR(255)) NULL
    - From_Entity_Id (VARCHAR(255)) NULL
    - Is_PostPaid (VARCHAR(255)) NULL
    - Is_Special (BIT) NULL
    - Mobile (VARCHAR(255)) NULL
    - Product_Id (VARCHAR(255)) NULL
    - Provider (VARCHAR(255)) NULL
    - Service_Type (VARCHAR(255)) NULL
    - Ref_No (VARCHAR(255)) NULL
    - To_Entity_Id (VARCHAR(255)) NULL
    - transactionOrigin (VARCHAR(255)) NULL
    - transactionType (VARCHAR(255)) NULL

## Table: Jri_Prepaid_Res
  Table: Jri_Prepaid_Res
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - Amount (VARCHAR(255)) NULL
    - Is_Post_Paid (VARCHAR(255)) NULL
    - Mobile_No (VARCHAR(255)) NULL
    - Provider (VARCHAR(255)) NULL
    - Service_Type (VARCHAR(255)) NULL
    - Status (VARCHAR(255)) NULL
    - Ref_No (VARCHAR(255)) NULL
    - transactionReference (VARCHAR(255)) NULL

## Table: PG_Reversal_Batch
  Table: PG_Reversal_Batch
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - inputData (VARCHAR(255)) NULL
    - responseData (VARCHAR(255)) NULL
    - success (BIT) NOT NULL

## Table: PaymentIdRequest
  Table: PaymentIdRequest
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - amount (DOUBLE) NULL
    - entity_id (VARCHAR(255)) NULL
    - payment_req_id (VARCHAR(255)) NULL
    - pgProvider (INTEGER) NULL

## Table: Pg_Response
  Table: Pg_Response
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - accountID (VARCHAR(255)) NULL
    - amount (VARCHAR(255)) NULL
    - billingAddress (VARCHAR(255)) NULL
    - billingCity (VARCHAR(255)) NULL
    - billingCountry (VARCHAR(255)) NULL
    - billingEmail (VARCHAR(255)) NULL
    - billingName (VARCHAR(255)) NULL
    - billingPhone (VARCHAR(255)) NULL
    - billingPostalCode (VARCHAR(255)) NULL
    - billingState (VARCHAR(255)) NULL
    - dateCreated (VARCHAR(255)) NULL
    - deliveryAddress (VARCHAR(255)) NULL
    - deliveryCity (VARCHAR(255)) NULL
    - deliveryCountry (VARCHAR(255)) NULL
    - deliveryName (VARCHAR(255)) NULL
    - deliveryPhone (VARCHAR(255)) NULL
    - deliveryPostalCode (VARCHAR(255)) NULL
    - deliveryState (VARCHAR(255)) NULL
    - description (VARCHAR(255)) NULL
    - isFlagged (VARCHAR(255)) NULL
    - merchantRefNo (VARCHAR(255)) NULL
    - mode (VARCHAR(255)) NULL
    - paymentID (VARCHAR(255)) NULL
    - paymentMethod (VARCHAR(255)) NULL
    - paymentMode (VARCHAR(255)) NULL
    - paymentStatus (VARCHAR(255)) NULL
    - requestID (VARCHAR(255)) NULL
    - responseCode (VARCHAR(255)) NULL
    - responseMessage (VARCHAR(255)) NULL
    - secureHash (VARCHAR(255)) NULL
    - transactionID (VARCHAR(255)) NULL

## Table: REVINFO
  Table: REVINFO
    - REV (INTEGER) NOT NULL
    - REVTSTMP (BIGINT) NULL

## Table: RechargeTxn_Response
  Table: RechargeTxn_Response
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - Api_Name (VARCHAR(255)) NULL
    - Auth_Code (VARCHAR(255)) NULL
    - Entity_Id (VARCHAR(255)) NULL
    - Error_Code (VARCHAR(255)) NULL
    - Error_Msg (VARCHAR(255)) NULL
    - User_Number (VARCHAR(255)) NULL
    - Result_Code (VARCHAR(255)) NULL
    - Session_Id (VARCHAR(255)) NULL
    - To_Entity_Id (VARCHAR(255)) NULL
    - Txn_Date (VARCHAR(255)) NULL
    - Trans_Id (VARCHAR(255)) NULL
    - Txn_Status (VARCHAR(255)) NULL
    - Recharge_Req_fkey (BIGINT) NULL
    - bill_date (VARCHAR(255)) NULL
    - bill_due_date (VARCHAR(255)) NULL
    - bill_number (VARCHAR(255)) NULL
    - customer_name (VARCHAR(255)) NULL
    - outstating_bill_amount (VARCHAR(255)) NULL
    - partial_allowed (VARCHAR(255)) NULL
    - outstatnding_bill_amount (VARCHAR(255)) NULL

## Table: Recharge_Req
  Table: Recharge_Req
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - Amount (DOUBLE) NULL
    - Business (VARCHAR(255)) NULL
    - Business_Entity_Id (VARCHAR(255)) NULL
    - Comment (VARCHAR(255)) NULL
    - External_Txn_Id (VARCHAR(255)) NULL
    - From_Entity_Id (VARCHAR(255)) NULL
    - User_Number (VARCHAR(255)) NULL
    - Operator_Code (INTEGER) NULL
    - Product_Id (VARCHAR(255)) NULL
    - To_Entity_Id (VARCHAR(255)) NULL
    - Special (BIT) NULL
    - session_id (VARCHAR(255)) NULL

## Table: Recharge_Req_RechargeTxn_Response
  Table: Recharge_Req_RechargeTxn_Response
    - pkey (BIGINT) NOT NULL
    - Recharge_Req_pkey (BIGINT) NOT NULL
    - rechargeTxnResponseList_pkey (BIGINT) NOT NULL
    - FOREIGN KEY (rechargeTxnResponseList_pkey) REFERENCES RechargeTxn_Response(pkey)
    - FOREIGN KEY (Recharge_Req_pkey) REFERENCES Recharge_Req(pkey)

## Table: Recharge_Reversal_Batch
  Table: Recharge_Reversal_Batch
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - inputData (VARCHAR(2550)) NULL
    - responseData (VARCHAR(2550)) NULL
    - success (BIT) NOT NULL

## Table: TagThreshold
  Table: TagThreshold
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - tag_class (VARCHAR(20)) NOT NULL
    - min_balance (DOUBLE) NULL
    - branch_fk (BIGINT) NOT NULL
    - FOREIGN KEY (branch_fk) REFERENCES branch(pkey)

## Table: account_closure_trail
  Table: account_closure_trail
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - sclcr_fkey (BIGINT) NULL
    - account_no (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - maturity_amount (DOUBLE) NULL
    - execution_step (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - retry_count (INTEGER) NULL
    - enquiry_amount (DOUBLE) NULL
    - message (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL

## Table: account_details
  Table: account_details
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - accountCurrency (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - accountNo (TEXT) NULL
    - accountStatus (INTEGER) NULL
    - accountType (INTEGER) NULL
    - bankId (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - branchId (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - defaultAccount (BIT) NULL
    - entityId (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - ifscCode (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - amount (DOUBLE) NULL
    - schemeCode (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - kitNo (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - paymentRef (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - fundingAccountNo (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - modeOfCreation (VARCHAR(255)) NULL
    - isRetryAble (TINYINT) NULL
    - paymentCategory (INTEGER) NULL
    - hashAccountNo (VARCHAR(512)) NULL

## Table: account_provider
  Table: account_provider
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - description (VARCHAR(255)) NULL
    - name (VARCHAR(255)) NULL
    - publicKey (LONGBLOB) NULL
    - status (INTEGER) NULL

## Table: address
  Table: address
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - city (VARCHAR(255)) NULL
    - country (VARCHAR(255)) NULL
    - county (VARCHAR(255)) NULL
    - state (VARCHAR(255)) NULL
    - zip_code (VARCHAR(255)) NULL

## Table: address_customer
  Table: address_customer
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - address1 (MEDIUMTEXT) NULL
    - address2 (MEDIUMTEXT) NULL
    - address3 (MEDIUMTEXT) NULL
    - address4 (MEDIUMTEXT) NULL
    - city (MEDIUMTEXT) NULL
    - country (MEDIUMTEXT) NULL
    - pinCode (MEDIUMTEXT) NULL
    - state (MEDIUMTEXT) NULL
    - title (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - customer_fkey (BIGINT) NULL
    - addressType (INTEGER) NULL
    - hashAddress1 (VARCHAR(512) COLLATE "utf8mb4_unicode_ci") NULL
    - hashAddress2 (VARCHAR(512) COLLATE "utf8mb4_unicode_ci") NULL
    - hashAddress3 (VARCHAR(512) COLLATE "utf8mb4_unicode_ci") NULL
    - hashAddress4 (VARCHAR(512) COLLATE "utf8mb4_unicode_ci") NULL
    - hashCity (VARCHAR(512) COLLATE "utf8mb4_unicode_ci") NULL
    - hashState (VARCHAR(512) COLLATE "utf8mb4_unicode_ci") NULL
    - hashCountry (VARCHAR(512) COLLATE "utf8mb4_unicode_ci") NULL
    - hashPinCode (VARCHAR(512) COLLATE "utf8mb4_unicode_ci") NULL
    - FOREIGN KEY (customer_fkey) REFERENCES business_entity(pkey)

## Table: address_verification_results
  Table: address_verification_results
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - postal_code (VARCHAR(255)) NULL
    - street (VARCHAR(255)) NULL

## Table: amount_load
  Table: amount_load
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - amount (DOUBLE) NULL
    - business (VARCHAR(255)) NULL
    - businessId (VARCHAR(255)) NULL
    - description (VARCHAR(255)) NULL
    - fromEntityId (VARCHAR(255)) NULL
    - loadDate (DATETIME) NULL
    - productId (VARCHAR(255)) NULL
    - transactionId (BIGINT) NULL
    - desctiption (VARCHAR(255)) NULL
    - load_date (DATETIME) NULL
    - load_status (INTEGER) NULL
    - kit_fkey (BIGINT) NULL
    - from_wallet_fkey (BIGINT) NULL
    - product_fkey (BIGINT) NULL
    - fromName (VARCHAR(255)) NULL
    - corporate_name (VARCHAR(255)) NULL
    - verification_no (VARCHAR(255)) NULL

## Table: amount_stage_debit
  Table: amount_stage_debit
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - totalAmount (DOUBLE) NULL
    - amountToBeDebited (DOUBLE) NULL
    - debitStatus (VARCHAR(1) COLLATE "latin1_swedish_ci") NULL
    - debitPriority (INTEGER) NULL
    - business (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - description (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - external_txn_id (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - fromEntityId (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - fromProductId (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - toBusiness (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - toEntityId (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - toProductId (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - transactionType (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - debitDate (DATETIME) NULL
    - transactionId (VARCHAR(500) COLLATE "latin1_swedish_ci") NULL
    - corporate_name (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - verification_no (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - rrn (VARCHAR(25)) NULL
    - authCode (VARCHAR(25)) NULL
    - kitNo (VARCHAR(25)) NULL

## Table: api_credentials
  Table: api_credentials
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - user_email (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - password (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - provider (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - organization (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - secretKey (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - expirationMillis (BIGINT) NULL

## Table: api_version
  Table: api_version
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - app_name (VARCHAR(255)) NULL
    - base_url (VARCHAR(255)) NULL
    - current_version (BIGINT) NULL
    - db_version (VARCHAR(255)) NULL
    - min_req_version (BIGINT) NULL
    - update_text (VARCHAR(255)) NULL

## Table: apportionment_history
  Table: apportionment_history
    - pkey (BIGINT) NOT NULL
    - amount (DOUBLE) NULL
    - created (DATETIME) NULL
    - credit_txn (BIGINT) NULL
    - debit_txn (BIGINT) NULL
    - knockOffDate (DATETIME) NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - customer_fkey (BIGINT) NULL
    - overLimitAmount (DOUBLE) NULL

## Table: asset_revolver_classification
  Table: asset_revolver_classification
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - from_dpd (INTEGER) NULL
    - to_dpd (INTEGER) NULL
    - internal_asset_type (VARCHAR(50) COLLATE "utf8mb4_unicode_ci") NULL
    - external_asset_type (VARCHAR(50) COLLATE "utf8mb4_unicode_ci") NULL
    - type (VARCHAR(20) COLLATE "utf8mb4_unicode_ci") NULL
    - revolver (BIGINT) NULL
    - internal_asset_rank (INTEGER) NULL
    - external_asset_rank (INTEGER) NULL
    - FOREIGN KEY (revolver) REFERENCES revolver_category(pkey)

## Table: asset_type_logs
  Table: asset_type_logs
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - customer_fkey (BIGINT) NULL
    - old_asset_type_internal (VARCHAR(255)) NULL
    - new_asset_type_internal (VARCHAR(255)) NULL
    - old_asset_type_external (VARCHAR(255)) NULL
    - new_asset_type_external (VARCHAR(255)) NULL
    - old_dpd_updated_date (DATETIME) NULL
    - new_dpd_updated_date (DATETIME) NULL

## Table: auth_initiate_reponse
  Table: auth_initiate_reponse
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - Url_Id (VARCHAR(255)) NULL
    - auth_status (VARCHAR(255)) NULL
    - cardholder_id (VARCHAR(255)) NULL
    - errorcode (VARCHAR(255)) NULL
    - issuer_guid (VARCHAR(255)) NULL
    - otp (VARCHAR(255)) NULL
    - status (INTEGER) NULL
    - unique_value (VARCHAR(255)) NULL
    - request_fkey (BIGINT) NULL
    - FOREIGN KEY (request_fkey) REFERENCES auth_initiate_request(pkey)

## Table: auth_initiate_request
  Table: auth_initiate_request
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - card_exp_date (VARCHAR(255)) NULL
    - card_holder_status (VARCHAR(255)) NULL
    - card_no (VARCHAR(255)) NULL
    - cvd2 (VARCHAR(255)) NULL
    - language_code (VARCHAR(255)) NULL
    - otp (VARCHAR(255)) NULL
    - tenant (VARCHAR(255)) NULL
    - tran_id (VARCHAR(255)) NULL
    - error_code (VARCHAR(255)) NULL

## Table: auto_sweepin_config
  Table: auto_sweepin_config
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (TINYINT) NULL
    - version (BIGINT) NULL
    - business_fkey (BIGINT) NOT NULL
    - sweepin_enabled (TINYINT) NULL
    - sweepin_priority (INTEGER) NULL
    - sweepin_threshold (DOUBLE) NULL
    - max_sweepin_amount (DOUBLE) NULL
    - FOREIGN KEY (business_fkey) REFERENCES business_entity(pkey)

## Table: bank_customer
  Table: bank_customer
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - entity_id (VARCHAR(255)) NULL
    - tenant_name (VARCHAR(255)) NULL
    - first_name (TEXT) NULL
    - last_name (TEXT) NULL
    - date_of_birth (TEXT) NULL
    - email_address (VARCHAR(512)) NULL
    - hash_email_address (VARCHAR(512)) NULL
    - mobile_number (VARCHAR(512)) NULL
    - hash_mobile_number (VARCHAR(512)) NULL
    - cif (VARCHAR(512)) NULL
    - hash_cif (VARCHAR(512)) NULL
    - national_id (VARCHAR(512)) NULL
    - hash_national_id (VARCHAR(512)) NULL
    - kit (BIGINT) NULL
    - kit_no (VARCHAR(255)) NULL
    - card_no (VARCHAR(255)) NULL
    - kit_status (INTEGER) NULL
    - is_secondary (BIT) NULL
    - bin (VARCHAR(255)) NULL
    - network_type (VARCHAR(30)) NULL

## Table: beneficiary_details
  Table: beneficiary_details
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - accountType (INTEGER) NULL
    - activatedDate (DATETIME) NULL
    - beneficiaryAccountNo (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - beneficiaryId (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - beneficiaryName (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - beneficiaryType (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - cardNo (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - description (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - entityId (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - ifsc (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - nickName (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - status (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - transactionAllowed (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - beneficiaryBankName (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - beneficiaryEmail (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - beneficiaryMobile (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - beneficiaryAddress1 (VARCHAR(100)) NULL
    - beneficiaryAddress2 (VARCHAR(100)) NULL

## Table: billdesk_pg_response
  Table: billdesk_pg_response
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - additional_info1 (VARCHAR(255)) NULL
    - additional_info2 (VARCHAR(255)) NULL
    - additional_info3 (VARCHAR(255)) NULL
    - additional_info4 (VARCHAR(255)) NULL
    - additional_info5 (VARCHAR(255)) NULL
    - additional_info6 (VARCHAR(255)) NULL
    - additional_info7 (VARCHAR(255)) NULL
    - auth_status (VARCHAR(255)) NULL
    - bank_id (VARCHAR(255)) NULL
    - bank_merchant_id (VARCHAR(255)) NULL
    - bank_reference_no (VARCHAR(255)) NULL
    - check_sum (VARCHAR(255)) NULL
    - currency_name (VARCHAR(255)) NULL
    - customer_id (VARCHAR(255)) NULL
    - error_description (VARCHAR(255)) NULL
    - error_status (VARCHAR(255)) NULL
    - item_code (VARCHAR(255)) NULL
    - merchant_id (VARCHAR(255)) NULL
    - security_id (VARCHAR(255)) NULL
    - security_password (VARCHAR(255)) NULL
    - security_type (VARCHAR(255)) NULL
    - settlement_type (VARCHAR(255)) NULL
    - txn_amount (VARCHAR(255)) NULL
    - txn_date (VARCHAR(255)) NULL
    - txn_reference_no (VARCHAR(255)) NULL
    - txn_type (VARCHAR(255)) NULL
    - refund_status (VARCHAR(255)) NULL

## Table: bin
  Table: bin
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - bankName (VARCHAR(255)) NULL
    - bin (VARCHAR(255)) NULL
    - binType (INTEGER) NULL
    - customer (VARCHAR(255)) NULL
    - m2p (VARCHAR(255)) NULL
    - merchant (VARCHAR(255)) NULL
    - networkType (INTEGER) NULL
    - onUsMapping (VARCHAR(255)) NULL
    - priority (INTEGER) NULL

## Table: bin_group
  Table: bin_group
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - bankName (VARCHAR(255)) NULL
    - bin (VARCHAR(255)) NULL
    - binType (INTEGER) NULL
    - network_type (INTEGER) NULL
    - priority (INTEGER) NULL
    - customer_mapping (VARCHAR(255)) NULL
    - m2p_mapping (VARCHAR(255)) NULL
    - merchant_mapping (VARCHAR(255)) NULL
    - on_us_mapping (VARCHAR(255)) NULL
    - product_fkey (BIGINT) NULL
    - security_fkey (BIGINT) NULL
    - emvCardType_pkey (BIGINT) NULL
    - provider (VARCHAR(50)) NULL
    - parentBank (VARCHAR(50)) NULL
    - FOREIGN KEY (product_fkey) REFERENCES product(pkey)
    - FOREIGN KEY (emvCardType_pkey) REFERENCES emv_card_type(pkey)
    - FOREIGN KEY (security_fkey) REFERENCES security_key(pkey)

## Table: bin_grouping
  Table: bin_grouping
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - bin (VARCHAR(255)) NULL
    - fees (DOUBLE) NULL
    - product_id (VARCHAR(255)) NULL

## Table: block_code_config
  Table: block_code_config
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - block_code (INTEGER) NOT NULL
    - card_control_enabled (BIT) NOT NULL
    - issuance_enabled (BIT) NOT NULL
    - statement_enabled (BIT) NOT NULL
    - txn_types_enabled (TEXT) NULL
    - blocked_reports (VARCHAR(255)) NULL
    - single_use_reports (VARCHAR(255)) NULL
    - isReversible (BIT) NULL
    - frm_call_required (TINYINT) NULL

## Table: block_code_customer_mapping
  Table: block_code_customer_mapping
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - block_code (INTEGER) NOT NULL
    - block_reason (VARCHAR(255)) NOT NULL
    - customer_fkey (BIGINT) NOT NULL
    - block_inducer (INTEGER) NOT NULL

## Table: branch
  Table: branch
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - branch_code (VARCHAR(255)) NULL
    - branch_email (VARCHAR(255)) NULL
    - branch_mobile (VARCHAR(255)) NULL
    - branch_name (VARCHAR(255)) NULL
    - branch_phone (VARCHAR(255)) NULL
    - ifsc_code (VARCHAR(255)) NULL

## Table: bucket_config_override
  Table: bucket_config_override
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - interestRate (DOUBLE) NULL
    - minDuePercentage (DOUBLE) NULL
    - type (INTEGER) NULL
    - value (VARCHAR(255)) NULL
    - bucket (BIGINT) NULL
    - isActive (BIT) NULL

## Table: bucket_customer_mapping
  Table: bucket_customer_mapping
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - amount (DOUBLE) NULL
    - customer_fkey (BIGINT) NULL
    - interest_charged (DOUBLE) NULL
    - interest_waived (DOUBLE) NULL
    - interest_calculated_date (DATETIME) NULL
    - last_statement_generation_date (DATETIME) NULL
    - limit_utilization (DECIMAL(12, 2)) NULL
    - bucket (BIGINT) NULL
    - FOREIGN KEY (bucket) REFERENCES buckets(pkey)

## Table: bucket_customer_mapping_AUD
  Table: bucket_customer_mapping_AUD
    - pkey (BIGINT) NOT NULL
    - REV (INTEGER) NOT NULL
    - REVTYPE (TINYINT) NULL
    - amount (DOUBLE) NULL
    - customer_fkey (BIGINT) NULL
    - interest_charged (DOUBLE) NULL
    - interest_waived (DOUBLE) NULL
    - interest_calculated_date (DATETIME) NULL
    - last_statement_generation_date (DATETIME) NULL
    - limit_utilization (DECIMAL(12, 2)) NULL
    - bucket (BIGINT) NULL
    - FOREIGN KEY (REV) REFERENCES REVINFO(REV)

## Table: buckets
  Table: buckets
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - bucket (VARCHAR(255)) NULL
    - bucket_level (INTEGER) NULL
    - business (VARCHAR(255)) NULL
    - cashback_absolute (BIT) NULL
    - cashback_value (INTEGER) NULL
    - credit_free_period (INTEGER) NULL
    - next_statement_date (DATETIME) NULL
    - fees (DOUBLE) NULL
    - fees_absolute (BIT) NULL
    - interest_rate (DOUBLE) NULL
    - interest_till_paid (BIT) NULL
    - is_sub_limit_bucket (BIT) NULL
    - limit_utilization (DOUBLE) NULL
    - max_fees (DOUBLE) NULL
    - min_due_percentage (DOUBLE) NULL
    - min_fees (DOUBLE) NULL
    - point_for_amount (DOUBLE) NULL
    - revolver_bucket_level (INTEGER) NULL
    - valid_from (DATETIME) NULL
    - valid_to (DATETIME) NULL
    - card_type (BIGINT) NULL
    - cardType (BIGINT) NULL
    - is_rewards_applicable (BIT) NULL
    - bucket_transaction_category (VARCHAR(255)) NULL
    - write_off_bucket_level (INTEGER) NULL
    - bucket_category (VARCHAR(255)) NULL
    - FOREIGN KEY (cardType) REFERENCES card_type(pkey)
    - FOREIGN KEY (card_type) REFERENCES card_type(pkey)

## Table: buckets_AUD
  Table: buckets_AUD
    - pkey (BIGINT) NOT NULL
    - REV (INTEGER) NOT NULL
    - REVTYPE (TINYINT) NULL
    - bucket (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - bucket_level (INTEGER) NULL
    - cashback_absolute (BIT) NULL
    - cashback_value (INTEGER) NULL
    - credit_free_period (INTEGER) NULL
    - next_statement_date (DATETIME) NULL
    - fees (DECIMAL(12, 2)) NULL
    - interest_rate (DECIMAL(12, 2)) NULL
    - interest_till_paid (BIT) NULL
    - min_due_percentage (DECIMAL(12, 2)) NULL
    - point_for_amount (DECIMAL(12, 2)) NULL
    - valid_from (DATETIME) NULL
    - valid_to (DATETIME) NULL
    - card_type (BIGINT) NULL
    - revolver_bucket_level (INTEGER) NULL

## Table: business_account
  Table: business_account
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - account_provider (BIGINT) NULL
    - business_fkey (BIGINT) NULL
    - inboundAccountNo (VARCHAR(255)) NULL
    - outboundAccountNo (VARCHAR(255)) NULL
    - FOREIGN KEY (account_provider) REFERENCES account_provider(pkey)
    - FOREIGN KEY (business_fkey) REFERENCES business_entity(pkey)

## Table: business_account_business_account_detail
  Table: business_account_business_account_detail
    - pkey (BIGINT) NOT NULL
    - business_account_pkey (BIGINT) NOT NULL
    - accountDetails_pkey (BIGINT) NOT NULL
    - FOREIGN KEY (business_account_pkey) REFERENCES business_account(pkey)
    - FOREIGN KEY (accountDetails_pkey) REFERENCES business_account_detail(pkey)

## Table: business_account_detail
  Table: business_account_detail
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - keyDetail (VARCHAR(255)) NULL
    - valueDetail (VARCHAR(255)) NULL

## Table: business_custom_field
  Table: business_custom_field
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - fieldName (VARCHAR(255)) NULL
    - fieldValue (VARCHAR(500)) NULL
    - business_fkey (BIGINT) NULL
    - description (VARCHAR(50)) NULL
    - FOREIGN KEY (business_fkey) REFERENCES business_entity(pkey)

## Table: business_document
  Table: business_document
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - expiry_date (VARCHAR(255)) NULL
    - id_number (VARCHAR(255)) NULL
    - file_path (VARCHAR(255)) NULL
    - id_type (VARCHAR(255)) NULL
    - business_entity_fkey (BIGINT) NULL
    - FOREIGN KEY (business_entity_fkey) REFERENCES business_entity(pkey)

## Table: business_entity
  Table: business_entity
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - address (MEDIUMTEXT) NULL
    - address2 (MEDIUMTEXT) NULL
    - app_guid (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - auth_code (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - city (MEDIUMTEXT) NULL
    - connectionUrl (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - contact_no (MEDIUMTEXT) NULL
    - fax_no (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - work_phone_no (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - country (MEDIUMTEXT) NULL
    - countryOfIssue (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - description (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - emailAddress (MEDIUMTEXT) NULL
    - entity_id (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - entity_type (INTEGER) NULL
    - firstName (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - gender (INTEGER) NULL
    - hasCustomer (BIT) NULL
    - idNumber (MEDIUMTEXT) NULL
    - idType (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - isBlocked (BIT) NULL
    - dependent (BIT) NULL
    - lastName (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - pincode (INTEGER) NULL
    - privateKey (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - publicKey (LONGBLOB) NULL
    - special_date (DATETIME) NULL
    - nationality (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - origination_system (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - state (MEDIUMTEXT) NULL
    - status (INTEGER) NULL
    - title (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - yapcode (INTEGER) NULL
    - kit (BIGINT) NULL
    - parent_fkey (BIGINT) NULL
    - product_fkey (BIGINT) NULL
    - enc_yapcode (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - branch (BIGINT) NULL
    - sor_entity_id (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - customerSegment (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - shortName (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - middleName (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - hashEmailAddress (MEDIUMTEXT) NULL
    - hashIdNumber (VARCHAR(512) COLLATE "utf8mb4_unicode_ci") NULL
    - hashContactNo (VARCHAR(512) COLLATE "utf8mb4_unicode_ci") NULL
    - hashAddress2 (VARCHAR(512) COLLATE "utf8mb4_unicode_ci") NULL
    - hashAddress (VARCHAR(512) COLLATE "utf8mb4_unicode_ci") NULL
    - hashCity (VARCHAR(512) COLLATE "utf8mb4_unicode_ci") NULL
    - hashCountry (VARCHAR(512) COLLATE "utf8mb4_unicode_ci") NULL
    - hashState (VARCHAR(512) COLLATE "utf8mb4_unicode_ci") NULL
    - custom_field1 (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - custom_field2 (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - custom_field3 (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - custom_field4 (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - custom_field5 (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - DOB (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - customer (BIGINT) NULL
    - FOREIGN KEY (product_fkey) REFERENCES product(pkey)
    - FOREIGN KEY (customer) REFERENCES customer_entity_mapping(pkey)
    - FOREIGN KEY (kit) REFERENCES business_kit_mapping(pkey)
    - FOREIGN KEY (branch) REFERENCES branch(pkey)
    - FOREIGN KEY (parent_fkey) REFERENCES business_entity(pkey)

## Table: business_entity_mapping
  Table: business_entity_mapping
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - businessId (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - corporate (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - entityId (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - tenant (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL

## Table: business_flow
  Table: business_flow
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - flow (INTEGER) NULL
    - flowType (INTEGER) NULL
    - businessEntity (BIGINT) NULL
    - FOREIGN KEY (businessEntity) REFERENCES business_entity(pkey)

## Table: business_kit_mapping
  Table: business_kit_mapping
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - businessId (VARCHAR(255)) NULL
    - merchant_fkey (BIGINT) NULL
    - FOREIGN KEY (merchant_fkey) REFERENCES business_entity(pkey)

## Table: card_acceptor
  Table: card_acceptor
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - idCode (VARCHAR(255)) NULL
    - name (VARCHAR(255)) NULL
    - terminalId (VARCHAR(255)) NULL
    - address_fkey (BIGINT) NULL
    - FOREIGN KEY (address_fkey) REFERENCES address(pkey)

## Table: card_art_details
  Table: card_art_details
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - alias_name (VARCHAR(255)) NULL
    - fourth_line (VARCHAR(255)) NULL
    - card_art_no (VARCHAR(255)) NULL
    - kit_fkey (BIGINT) NULL
    - FOREIGN KEY (kit_fkey) REFERENCES kit(pkey)

## Table: card_request
  Table: card_request
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - address1 (VARCHAR(255)) NULL
    - address2 (VARCHAR(255)) NULL
    - city (VARCHAR(255)) NULL
    - country (VARCHAR(255)) NULL
    - email_address (VARCHAR(255)) NULL
    - otp (VARCHAR(255)) NULL
    - pin_code (VARCHAR(255)) NULL
    - state (VARCHAR(255)) NULL
    - status (INTEGER) NULL
    - customer_fkey (BIGINT) NULL
    - FOREIGN KEY (customer_fkey) REFERENCES business_entity(pkey)

## Table: card_status_response
  Table: card_status_response
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - cardStatus (INTEGER) NULL
    - npciResponseCode (VARCHAR(255)) NULL

## Table: card_type
  Table: card_type
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - allowedDaysAfterDueDayForEntireStmtLoan (INTEGER) NULL
    - annual_rate (DOUBLE) NULL
    - block_limit_emi_interest (BIT) NULL
    - card_category (VARCHAR(255)) NULL
    - card_category_level (INTEGER) NULL
    - card_closure_fee (DOUBLE) NULL
    - card_currency_code (VARCHAR(255)) NULL
    - card_fee (DOUBLE) NULL
    - cash_limit (DOUBLE) NULL
    - default_stmt_dates (TEXT) NULL
    - disallowed_txn_types_entire_loan (VARCHAR(255)) NULL
    - forex_markup (VARCHAR(255)) NULL
    - free_physical_statement (INTEGER) NULL
    - include_overLimit_for_minDue_calculation (BIT) NULL
    - instant_late_fee (BIT) NULL
    - late_payment_fee (VARCHAR(255)) NULL
    - max_allowed_loan (INTEGER) NULL
    - maxRevolverLvlAllowedForEntireStmtLoan (INTEGER) NULL
    - max_tenure_emi (INTEGER) NULL
    - membership_fee (DOUBLE) NULL
    - membership_renewal (VARCHAR(255)) NULL
    - membership_waiver_amount (DOUBLE) NULL
    - membership_waiver_period (VARCHAR(255)) NULL
    - min_amount_emi (DOUBLE) NULL
    - min_days_emi_conversion (INTEGER) NULL
    - min_tenure_emi (INTEGER) NULL
    - monthly_rate (DOUBLE) NULL
    - no_of_bt (INTEGER) NULL
    - cash_knock_off (INTEGER) NULL
    - longue_space (INTEGER) NULL
    - over_limit_fee (VARCHAR(255)) NULL
    - overLimit_minDue_percentage (DOUBLE) NULL
    - physical_statement_fee (DOUBLE) NULL
    - txn_limit (DOUBLE) NULL
    - closure_txn_last_n_days (INTEGER) NULL
    - allowBilledTxnForEmi (BIT) NULL
    - allowPartialKnockOffTxnForEmi (BIT) NULL
    - fixed_due_days (VARCHAR(255)) NULL
    - due_days_from_statement (VARCHAR(255)) NULL
    - bounce_fee (VARCHAR(255)) NULL
    - physical_card_fee (VARCHAR(255)) NULL
    - bank_pool_account_no (VARCHAR(255)) NULL
    - is_rewards_enabled (BIT) NULL
    - bucket_based_repayment_push_to_rewards (BIT) NULL
    - free_first_card_issuance (BIT) NULL
    - expiry_in_months (INTEGER) NULL
    - sub_txn_types_to_exclude_over_limit (TEXT) NULL
    - joining_fee_config (VARCHAR(255)) NULL
    - upi_org_id (VARCHAR(255)) NULL
    - exclude_card_replace_fee_reason_codes (VARCHAR(255)) NULL
    - card_rush_delivery_fee (VARCHAR(255)) NULL
    - card_bulk_delivery_fee (VARCHAR(255)) NULL
    - card_normal_delivery_fee (VARCHAR(255)) NULL
    - tad_fee (VARCHAR(255)) NULL
    - insurance_premium_flag (BIT) NULL
    - insurance_premium_fee (VARCHAR(255)) NULL
    - closure_dpd (INTEGER) NULL
    - closure_remainder_start_dpd (INTEGER) NULL
    - supplementary_card_fee (VARCHAR(255)) NULL
    - max_free_supplementary_card (INTEGER) NULL
    - billing_model (VARCHAR(10)) NULL
    - ignore_repayment_percentage (DOUBLE) NULL
    - margin_days_due_date (INTEGER) NULL
    - ignore_repayment_amount (DOUBLE) NULL
    - dpd_margin_days (INTEGER) NULL
    - annual_fee_for_supplementary_card (VARCHAR(255)) NULL
    - kit_activation_required (BIT) NULL
    - security_type (VARCHAR(50)) NULL
    - max_utilization_percentage (DOUBLE) NULL
    - documents_enabled (VARCHAR(50)) NULL
    - security_deposit_os_ver_for_NPA (BIT) NULL
    - default_card_renewal_config (BIT) NULL
    - spend_sub_txn_types (VARCHAR(700)) NULL
    - interest_day_count_method (VARCHAR(255)) NULL

## Table: card_verification_request
  Table: card_verification_request
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - acquirerCountryCode (VARCHAR(255)) NULL
    - acquiringBin (VARCHAR(255)) NULL
    - retrievalReferenceNumber (VARCHAR(255)) NULL
    - systemsTraceAuditNumber (VARCHAR(255)) NULL
    - cvv2 (VARCHAR(255)) NULL
    - expiry (VARCHAR(255)) NULL
    - acc_no (VARCHAR(255)) NULL
    - address_verification_results_fkey (BIGINT) NULL
    - card_acceptor_fkey (BIGINT) NULL
    - FOREIGN KEY (address_verification_results_fkey) REFERENCES address_verification_results(pkey)
    - FOREIGN KEY (card_acceptor_fkey) REFERENCES card_acceptor(pkey)

## Table: cardtype_sublimit_mapping
  Table: cardtype_sublimit_mapping
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - allowed_limit (DOUBLE) NULL
    - subLimitType (VARCHAR(255)) NULL
    - card_type (BIGINT) NULL
    - FOREIGN KEY (card_type) REFERENCES card_type(pkey)

## Table: channel
  Table: channel
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - atm (BIT) NULL
    - authorization (INTEGER) NULL
    - cardType (INTEGER) NULL
    - channel (VARCHAR(255)) NULL
    - description (VARCHAR(255)) NULL
    - kyc (BIT) NULL
    - priority (INTEGER) NULL
    - providerId (VARCHAR(255)) NULL
    - registration (BIT) NULL
    - product_pkey (BIGINT) NULL
    - maxBalance (DOUBLE) NULL
    - minBalance (DOUBLE) NULL
    - FOREIGN KEY (product_pkey) REFERENCES product(pkey)
    - FOREIGN KEY (product_pkey) REFERENCES product(pkey)

## Table: closure_inducer_config
  Table: closure_inducer_config
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - inducer (VARCHAR(100) COLLATE "utf8mb4_unicode_ci") NULL
    - closure_config (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - workflow_pause_step (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL

## Table: communication
  Table: communication
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - contact_no (VARCHAR(255)) NULL
    - customer_fkey (BIGINT) NULL
    - email_id (VARCHAR(255)) NULL
    - notification (BIT) NULL

## Table: company_info
  Table: company_info
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - comapany_category (INTEGER) NULL
    - company_name (VARCHAR(255)) NULL

## Table: corporate_Details
  Table: corporate_Details
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - authority (VARCHAR(255)) NULL
    - borrowerShortName (VARCHAR(255)) NULL
    - borrowersLegalConstitiution (VARCHAR(255)) NULL
    - borrowersName (VARCHAR(255)) NULL
    - businessCategory (VARCHAR(255)) NULL
    - classOfActivity1 (VARCHAR(255)) NULL
    - classOfActivity2 (VARCHAR(255)) NULL
    - classOfActivity3 (VARCHAR(255)) NULL
    - companyIdentificationNumber (VARCHAR(255)) NULL
    - creditRating (VARCHAR(255)) NULL
    - creditRatingExpiryDate (VARCHAR(255)) NULL
    - creditRatingIssueDate (VARCHAR(255)) NULL
    - creditRatingProvider (VARCHAR(255)) NULL
    - crn (VARCHAR(255)) NULL
    - doi (VARCHAR(255)) NULL
    - duns (VARCHAR(255)) NULL
    - entityId (VARCHAR(255)) NULL
    - financialYear (VARCHAR(255)) NULL
    - industryType (VARCHAR(255)) NULL
    - mid (VARCHAR(255)) NULL
    - numberOfEmployee (VARCHAR(255)) NULL
    - officeTelephoneNo (VARCHAR(255)) NULL
    - officeTeleponeNoArea (VARCHAR(255)) NULL
    - salesFigure (VARCHAR(255)) NULL
    - serviceTax (VARCHAR(255)) NULL
    - sicCode (VARCHAR(255)) NULL
    - tin (VARCHAR(255)) NULL
    - gstNumber (VARCHAR(255)) NULL

## Table: corporate_channel
  Table: corporate_channel
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - priority (INTEGER) NULL
    - registration (BIT) NULL
    - channel_pkey (BIGINT) NULL
    - corporate_fkey (BIGINT) NULL
    - FOREIGN KEY (channel_pkey) REFERENCES channel(pkey)
    - FOREIGN KEY (corporate_fkey) REFERENCES business_entity(pkey)

## Table: corporate_cust_mapping
  Table: corporate_cust_mapping
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - entityId (VARCHAR(255)) NULL
    - tenant (VARCHAR(255)) NULL
    - corporate_fkey (BIGINT) NULL
    - FOREIGN KEY (corporate_fkey) REFERENCES business_entity(pkey)

## Table: corporate_custom_fields
  Table: corporate_custom_fields
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - domain_key (VARCHAR(255)) NULL
    - domain_type (INTEGER) NULL
    - field (VARCHAR(255)) NULL
    - value (VARCHAR(255)) NULL

## Table: corporate_rule
  Table: corporate_rule
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - allow (BIT) NULL
    - bin (VARCHAR(255)) NULL
    - from_format (VARCHAR(255)) NULL
    - is_child (BIT) NULL
    - set_field (VARCHAR(255)) NULL
    - set_type (VARCHAR(255)) NULL
    - set_value (VARCHAR(255)) NULL
    - to_format (VARCHAR(255)) NULL
    - restriction_type (INTEGER) NULL
    - child_rule (BIGINT) NULL
    - mastercard_field (BIGINT) NULL
    - rulegrouping_fkey (BIGINT) NULL
    - rupay_field (BIGINT) NULL
    - visa_field (BIGINT) NULL
    - FOREIGN KEY (rulegrouping_fkey) REFERENCES rule_group(pkey)
    - FOREIGN KEY (rupay_field) REFERENCES network_restricted_fields(pkey)
    - FOREIGN KEY (mastercard_field) REFERENCES network_restricted_fields(pkey)
    - FOREIGN KEY (child_rule) REFERENCES corporate_rule(pkey)
    - FOREIGN KEY (visa_field) REFERENCES network_restricted_fields(pkey)

## Table: corporate_transaction
  Table: corporate_transaction
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - amount (VARCHAR(255)) NULL
    - balance (VARCHAR(255)) NULL
    - corporate (VARCHAR(255)) NULL
    - description (VARCHAR(255)) NULL
    - tx_ref (VARCHAR(255)) NULL
    - txn_type (VARCHAR(255)) NULL
    - networkType (INTEGER) NULL
    - ext_txn_id (VARCHAR(100)) NULL
    - tenant (VARCHAR(20)) NULL
    - rrn (VARCHAR(20)) NULL
    - kit_no (VARCHAR(20)) NULL
    - network_id (VARCHAR(255)) NULL
    - txn_network (INTEGER) NULL

## Table: create_loan_pending_requests
  Table: create_loan_pending_requests
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - bnpl (BIT) NOT NULL
    - entityId (VARCHAR(255)) NULL
    - loanAmount (DOUBLE) NULL
    - loanId (VARCHAR(255)) NULL
    - extTxnId (VARCHAR(255)) NULL
    - status (INTEGER) NULL
    - advEmiAmount (DOUBLE) NULL
    - tenure (INTEGER) NULL
    - retryCount (INTEGER) NULL
    - next_installment_date (DATETIME) NULL

## Table: create_transaction_reqest
  Table: create_transaction_reqest
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - amount (DOUBLE) NULL
    - businessEntityId (VARCHAR(255)) NULL
    - businessId (VARCHAR(255)) NULL
    - businessType (VARCHAR(255)) NULL
    - channel (VARCHAR(255)) NULL
    - description (VARCHAR(255)) NULL
    - externalTransactionId (VARCHAR(255)) NULL
    - fromBalance (DOUBLE) NULL
    - fromBusinessId (VARCHAR(255)) NULL
    - fromEntityId (VARCHAR(255)) NULL
    - fromName (VARCHAR(255)) NULL
    - fromProductId (VARCHAR(255)) NULL
    - mcc (VARCHAR(255)) NULL
    - merchantData (VARCHAR(255)) NULL
    - productId (VARCHAR(255)) NULL
    - stageType (INTEGER) NULL
    - toBalance (DOUBLE) NULL
    - toBusinessId (VARCHAR(255)) NULL
    - toEntityId (VARCHAR(255)) NULL
    - toName (VARCHAR(255)) NULL
    - transactionOrigin (VARCHAR(255)) NULL
    - transactionType (VARCHAR(255)) NULL
    - txnStatus (INTEGER) NULL

## Table: credit_bureau_data
  Table: credit_bureau_data
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - avg_credit_card_payment (DOUBLE) NULL
    - credit_score (INTEGER) NULL
    - entity_id (VARCHAR(255)) NULL
    - no_of_credit_cards (INTEGER) NULL
    - no_of_inquiries (INTEGER) NULL
    - no_of_loans (INTEGER) NULL
    - pan (VARCHAR(255)) NULL

## Table: credit_fee_configuration
  Table: credit_fee_configuration
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - absolute (BIT) NULL
    - fee_rule_name (VARCHAR(255)) NULL
    - fee_type (VARCHAR(255)) NULL
    - fees (DOUBLE) NULL
    - max_amount (DOUBLE) NULL
    - max_fees (DOUBLE) NULL
    - min_amount (DOUBLE) NULL
    - min_fees (DOUBLE) NULL
    - from_dpd (INTEGER) NULL
    - to_dpd (INTEGER) NULL

## Table: credit_fee_transaction
  Table: credit_fee_transaction
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - amount (DOUBLE) NULL
    - transaction_bucket (BIGINT) NULL
    - customer_fkey (BIGINT) NULL
    - ext_transaction_id (VARCHAR(255)) NULL
    - sub_txn_type (VARCHAR(255)) NULL
    - transaction_date (DATETIME) NULL
    - txn_description (VARCHAR(255)) NULL
    - txn_type (VARCHAR(255)) NULL
    - statement_mapping (BIGINT) NULL

## Table: credit_induced_failed_txn
  Table: credit_induced_failed_txn
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - amount (DOUBLE) NULL
    - description (VARCHAR(255)) NULL
    - entityId (VARCHAR(255)) NULL
    - extTxnId (VARCHAR(255)) NULL
    - failedTxnType (INTEGER) NULL
    - lastErrorMessage (VARCHAR(255)) NULL
    - retryCount (INTEGER) NULL
    - status (INTEGER) NULL
    - transactionType (INTEGER) NULL
    - txnCreated (DATETIME) NULL
    - txnId (VARCHAR(255)) NULL
    - txnOrigin (INTEGER) NULL
    - loanRepaymentTxnType (INTEGER) NULL
    - payload (TEXT) NULL
    - lienMarkAmount (BIT) NULL
    - dependentPkey (BIGINT) NULL
    - lastErrorCode (VARCHAR(15)) NULL

## Table: credit_line_closure_request
  Table: credit_line_closure_request
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - entity_id (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - reason (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - os_validation (TINYINT) NULL
    - status (VARCHAR(20) COLLATE "utf8mb4_unicode_ci") NULL
    - message (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - inducer (VARCHAR(100) COLLATE "utf8mb4_unicode_ci") NULL
    - request_flow (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - current_status (VARCHAR(20) COLLATE "utf8mb4_unicode_ci") NULL
    - metadata (LONGBLOB) NULL
    - workflow_pause_step (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL

## Table: credit_processed_file
  Table: credit_processed_file
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - file_name (VARCHAR(255)) NULL
    - last_state (VARCHAR(255)) NULL
    - lines_processed (INTEGER) NULL

## Table: credit_product_config
  Table: credit_product_config
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - fieldName (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - fieldValue (TEXT COLLATE "utf8mb4_unicode_ci") NULL
    - customerFkey (BIGINT) NULL
    - FOREIGN KEY (customerFkey) REFERENCES business_entity(pkey)

## Table: credit_rule
  Table: credit_rule
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - billing_cycle (VARCHAR(255)) NULL
    - business_cash_limit (DOUBLE) NULL
    - business_limit (DOUBLE) NULL
    - charge_instant_over_limit_fee (BIT) NULL
    - charge_over_limit_fee_by_sub_limit (BIT) NULL
    - charge_single_over_sub_limit (BIT) NULL
    - check_total_sublimit_with_overall_limit (BIT) NULL
    - closure_txn_last_n_days (INTEGER) NULL
    - dpd_margin_days (INTEGER) NULL
    - fixed_due_date (VARCHAR(255)) NULL
    - days_from_statement (INTEGER) NULL
    - entity_fkey (BIGINT) NULL
    - external_fee_charge (BIT) NULL
    - ignore_repayment_amount (DOUBLE) NULL
    - margin_days_due_date (INTEGER) NULL
    - minimum_min_due (DOUBLE) NULL
    - monthly_statements (INTEGER) NULL
    - marigin_allowed (DOUBLE) NULL
    - rewards_push_realtime (BIT) NULL
    - rp_business (VARCHAR(255)) NULL
    - rp_corporate (VARCHAR(255)) NULL
    - secured (BIT) NULL
    - service_tax (DOUBLE) NULL
    - statement_date (VARCHAR(255)) NULL
    - statement_days (INTEGER) NULL
    - statement_process_days (VARCHAR(255)) NULL
    - statement_template (VARCHAR(255)) NULL
    - template_location (VARCHAR(255)) NULL
    - transaction_version (VARCHAR(255)) NULL
    - closure_notified_days (INTEGER) NULL
    - remainder_days (INTEGER) NULL
    - reverse_interest_refund (BIT) NULL
    - remainder_sent_days (INTEGER) NULL
    - prePaidPreCloseLoan (BIT) NULL
    - prePaidCancelLoan (BIT) NULL
    - enablePartEmiCancellation (BIT) NULL
    - enableEmiCancellation (BIT) NULL
    - billing_cycle_type (INTEGER) NULL
    - billing_cycle_interval (INTEGER) NULL
    - charge_revolver_interest_tax (BIT) NULL
    - charge_late_fee_daily (BIT) NULL
    - revolver_interval (INTEGER) NULL
    - payment_reminder_days_period (INTEGER) NULL
    - prePaidEntireOutstandingToSplitLoan (BIT) NULL
    - enable_accounting (BIT) NULL
    - enable_emi_conversion (BIT) NULL
    - activation_monitor_after_days (INTEGER) NULL
    - remainder_days_for_account_closure (INTEGER) NULL
    - payment_reminder_days_period_after_due_date (INTEGER) NULL
    - writeOffAndSettlement_notification_enabled (BIT) NULL
    - fd_dilution_on_outstanding (BIT) NULL
    - allow_extension_for_expired_entity (BIT) NULL
    - service_tax_type (VARCHAR(45)) NULL
    - npa_days (INTEGER) NULL
    - default_decimal_place (INTEGER) NULL
    - excess_payment_handling_type (INTEGER) NULL
    - refund_threshold_for_consent_absolute (DOUBLE) NULL
    - refund_threshold_for_consent_percentage (DOUBLE) NULL
    - refund_consent_expiry_days (INTEGER) NULL
    - action_post_expiry (INTEGER) NULL
    - rollback_dpd_mode (INTEGER) NULL
    - tax_reversible_on_fee_reversal (BIT) NULL
    - billingModel (VARCHAR(255)) NULL
    - ignoreRepaymentpercentage (DOUBLE) NULL
    - allow_knock_off_mad_balance_on_refunds (BIT) NULL
    - knock_off_mad_balance (BIT) NULL
    - renewal_card_status (VARCHAR(255)) NULL
    - renewal_expiry_card_notification (VARCHAR(255)) NULL
    - renewal_dpd_check_flag (INTEGER) NULL
    - renewal_dpd_check_history_count (INTEGER) NULL
    - renewal_dpd_margin_days_flag (INTEGER) NULL
    - renewal_kit_allocation_date (INTEGER) NULL
    - renewal_kit_allocation_flag (BIT) NULL
    - credit_product_category (VARCHAR(55)) NULL
    - statement_billing_frequency (VARCHAR(55)) NULL
    - dpd_days_technical_write_off (INTEGER) NULL
    - fee_and_tax_reversal_type (VARCHAR(20)) NULL
    - non_usage_account_closure_counter (INTEGER) NULL
    - npa_external_asset_auto_upgrade (BIT) NULL
    - technical_write_off_dates (VARCHAR(255)) NULL
    - npa_rollback (BIT) NULL
    - npa_dpd_rollback (BIT) NULL
    - npa_internal_asset_rollback (BIT) NULL
    - set_npa_date_inclusive_of_due_date (BIT) NULL

## Table: credit_rule_configuration
  Table: credit_rule_configuration
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - acquirer (VARCHAR(255)) NULL
    - country (VARCHAR(255)) NULL
    - currency (VARCHAR(255)) NULL
    - mcc (VARCHAR(255)) NULL
    - merchant (VARCHAR(255)) NULL
    - rule_name (VARCHAR(255)) NULL
    - terminal (VARCHAR(255)) NULL
    - txn (LONGTEXT) NULL
    - txn_origin (VARCHAR(255)) NULL
    - sub_txn_type (LONGTEXT) NULL
    - inclusive (BIT) NOT NULL
    - rule_expression (TEXT) NULL
    - transaction_from_date (DATETIME) NULL
    - transaction_to_date (DATETIME) NULL

## Table: cron_logs
  Table: cron_logs
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - jobName (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - jobOrder (INTEGER) NULL
    - message (TEXT COLLATE "utf8mb4_unicode_ci") NULL
    - forDate (DATE) NULL
    - jobStatus (BIT) NULL

## Table: cron_logs_config
  Table: cron_logs_config
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - jobName (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - jobOrder (INTEGER) NULL
    - previousJobOrder (INTEGER) NULL
    - tenant (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL

## Table: csp_request
  Table: csp_request
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - closedDate (VARCHAR(255)) NULL
    - description (VARCHAR(255)) NULL
    - modifiedDate (VARCHAR(255)) NULL
    - openDate (VARCHAR(255)) NULL
    - redmineId (VARCHAR(255)) NULL
    - requestDate (VARCHAR(255)) NULL
    - requestType (VARCHAR(255)) NULL
    - status (VARCHAR(255)) NULL
    - buis_ent_fkey (BIGINT) NULL
    - FOREIGN KEY (buis_ent_fkey) REFERENCES business_entity(pkey)

## Table: ctp_customer
  Table: ctp_customer
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - clickToPayCustomerId (VARCHAR(255)) NULL
    - entity_id (VARCHAR(255)) NULL
    - business_entity_fkey (BIGINT) NULL
    - ctp_entity_status (VARCHAR(255)) NULL
    - FOREIGN KEY (business_entity_fkey) REFERENCES business_entity(pkey)

## Table: ctp_payment
  Table: ctp_payment
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - clickToPayPaymentInstumentId (VARCHAR(255)) NULL
    - ctcustomer_pkey (BIGINT) NULL
    - kit_pkey (BIGINT) NULL
    - ctp_kit_status (VARCHAR(255)) NULL
    - FOREIGN KEY (kit_pkey) REFERENCES kit(pkey)
    - FOREIGN KEY (ctcustomer_pkey) REFERENCES ctp_customer(pkey)

## Table: ctp_requestIdTracking
  Table: ctp_requestIdTracking
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - request_trace_ID (VARCHAR(255)) NULL
    - entity_id (VARCHAR(255)) NULL
    - kit_number (VARCHAR(255)) NULL
    - event (VARCHAR(255)) NULL
    - status_ctp (VARCHAR(255)) NULL

## Table: cust_profile
  Table: cust_profile
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - appguid (VARCHAR(255)) NULL
    - business_id (VARCHAR(255)) NULL
    - first_name (VARCHAR(255)) NULL
    - isExists (BIT) NULL
    - last_name (VARCHAR(255)) NULL
    - mobile_no (VARCHAR(255)) NULL
    - special_date (DATETIME) NULL
    - yapcode (VARCHAR(255)) NULL
    - business (BIGINT) NULL
    - full_kyc_date (DATETIME) NULL
    - fullKyc_first_load_dte (DATETIME) NULL
    - first_load_date (DATETIME) NULL
    - FOREIGN KEY (business) REFERENCES business_entity(pkey)

## Table: custom_fields
  Table: custom_fields
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - domain_type (INTEGER) NULL
    - field (VARCHAR(255)) NULL
    - domain_key (BIGINT) NULL
    - value (VARCHAR(255)) NULL
    - aliasName (VARCHAR(255)) NULL
    - aliasPassword (VARCHAR(255)) NULL
    - cardAcceptorCity (VARCHAR(255)) NULL
    - cardAcceptorCountry (VARCHAR(255)) NULL
    - cardAcceptorName (VARCHAR(255)) NULL
    - cardAcceptorPostalCode (VARCHAR(255)) NULL
    - cardAcceptorState (VARCHAR(255)) NULL
    - consumerKey (VARCHAR(255)) NULL
    - ica (VARCHAR(255)) NULL
    - merchantId (VARCHAR(255)) NULL
    - p12FilePath (VARCHAR(255)) NULL
    - processorId (VARCHAR(255)) NULL
    - rtn (VARCHAR(255)) NULL
    - tenant (VARCHAR(255)) NULL
    - languageData (VARCHAR(255)) NULL
    - languageId (VARCHAR(255)) NULL
    - receiverAddress1 (VARCHAR(255)) NULL
    - receiverAddress2 (VARCHAR(255)) NULL
    - receiverAddressCity (VARCHAR(255)) NULL
    - receiverCountry (VARCHAR(255)) NULL
    - receiverDOB (VARCHAR(255)) NULL
    - receiverPhone (VARCHAR(255)) NULL
    - receiverPinCode (VARCHAR(255)) NULL
    - receiverState (VARCHAR(255)) NULL
    - senderAddress1 (VARCHAR(255)) NULL
    - senderAddress2 (VARCHAR(255)) NULL
    - senderDOB (VARCHAR(255)) NULL
    - state (VARCHAR(255)) NULL
    - channel (VARCHAR(255)) NULL
    - fundingSource (VARCHAR(255)) NULL
    - mastercardAssignedId (VARCHAR(255)) NULL
    - mcc (VARCHAR(255)) NULL
    - network (VARCHAR(255)) NULL
    - participationId (VARCHAR(255)) NULL
    - partnerId (VARCHAR(255)) NULL
    - paymentType (VARCHAR(255)) NULL
    - bank (VARCHAR(255)) NULL
    - clientEncId (VARCHAR(255)) NULL
    - clientEncKeyPath (VARCHAR(255)) NULL
    - encKeyAlias (VARCHAR(255)) NULL
    - encKeyPwd (VARCHAR(255)) NULL
    - encp12FilePath (VARCHAR(255)) NULL

## Table: customer_bt_limit
  Table: customer_bt_limit
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - bt_limit (VARCHAR(255)) NULL
    - customer_fkey (BIGINT) NULL
    - FOREIGN KEY (customer_fkey) REFERENCES business_entity(pkey)

## Table: customer_credit
  Table: customer_credit
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - cash_limit (DOUBLE) NULL
    - child_statement (BIT) NULL
    - credit_limit (DOUBLE) NULL
    - credit_acct_status (INTEGER) NULL
    - current_statement_customer_mapping (BIGINT) NULL
    - last_statement_customer_mapping (BIGINT) NULL
    - last_statement_generated_date (DATETIME) NULL
    - next_statement_date (DATETIME) NULL
    - card_type (BIGINT) NULL
    - customer_fkey (BIGINT) NULL
    - bank_credit_limit (DOUBLE) NULL
    - statement_day (VARCHAR(255)) NULL
    - fixed_due_day (VARCHAR(255)) NULL
    - due_days_from_statement (INTEGER) NULL
    - closure_reason (VARCHAR(255)) NULL
    - expiry_date (DATETIME) NULL
    - repayment_percentage (DOUBLE) NULL
    - credit_shield_insurance (BIT) NULL
    - billing_entity (BIGINT) NULL
    - account_closure_date (DATETIME) NULL
    - is_moratorium_enabled (TINYINT) NULL
    - FOREIGN KEY (customer_fkey) REFERENCES business_entity(pkey)
    - FOREIGN KEY (card_type) REFERENCES card_type(pkey)

## Table: customer_entity_mapping
  Table: customer_entity_mapping
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(64) COLLATE "utf8mb4_unicode_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(64) COLLATE "utf8mb4_unicode_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - customer_id (VARCHAR(64) COLLATE "utf8mb4_unicode_ci") NOT NULL
    - dpd (INTEGER) NULL
    - block_code (INTEGER) NULL

## Table: customer_income_category
  Table: customer_income_category
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - asset (DOUBLE) NULL
    - avg_credit_card_pay (DOUBLE) NULL
    - no_of_children (INTEGER) NULL
    - company_website (VARCHAR(255)) NULL
    - entity_fkey (BIGINT) NULL
    - no_of_dependants (INTEGER) NULL
    - income_category (INTEGER) NULL
    - official_mail_id (VARCHAR(255)) NULL
    - married (BIT) NULL
    - metro (BIT) NULL
    - monthly_emi (DOUBLE) NULL
    - monthly_income (DOUBLE) NULL
    - no_credit_cards (INTEGER) NULL
    - no_loans (INTEGER) NULL
    - rent_value (DOUBLE) NULL
    - rented (BIT) NULL
    - yearly_income (DOUBLE) NULL
    - company_profile (BIGINT) NULL
    - FOREIGN KEY (company_profile) REFERENCES company_info(pkey)

## Table: customer_parameters
  Table: customer_parameters
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - address (VARCHAR(255)) NULL
    - address2 (VARCHAR(255)) NULL
    - city (VARCHAR(255)) NULL
    - contactNo (VARCHAR(255)) NULL
    - country (VARCHAR(255)) NULL
    - countryOfIssue (VARCHAR(255)) NULL
    - description (VARCHAR(255)) NULL
    - emailAddress (VARCHAR(255)) NULL
    - firstName (VARCHAR(255)) NULL
    - gender (INTEGER) NULL
    - idNumber (VARCHAR(255)) NULL
    - idType (VARCHAR(255)) NULL
    - lastName (VARCHAR(255)) NULL
    - pincode (INTEGER) NULL
    - state (VARCHAR(255)) NULL
    - title (VARCHAR(255)) NULL
    - business_fkey (BIGINT) NOT NULL
    - FOREIGN KEY (business_fkey) REFERENCES business_entity(pkey)

## Table: customer_report_data
  Table: customer_report_data
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - customer_Fkey (VARCHAR(255)) NULL
    - report_stamped_date (DATE) NULL
    - current_balance (DOUBLE) NULL
    - wallet_balance (DOUBLE) NULL
    - amount_overdue (DOUBLE) NULL
    - principal_overdue (DOUBLE) NULL
    - interest_overdue (DOUBLE) NULL
    - fee_overdue (DOUBLE) NULL
    - other_overdue (DOUBLE) NULL
    - number_of_days_pastdue (BIGINT) NULL
    - last_payment_date (DATE) NULL
    - last_payment_amount (DOUBLE) NULL
    - credit_limit (DOUBLE) NULL
    - highest_amount_credit (DOUBLE) NULL
    - internal_asset_class (VARCHAR(255)) NULL
    - external_asset_class (VARCHAR(255)) NULL

## Table: customer_revolver_trail
  Table: customer_revolver_trail
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - currentRevolverDate (DATETIME) NULL
    - currentRevolverLevel (INTEGER) NULL
    - customerFkey (BIGINT) NULL
    - previousRevolverDate (DATETIME) NULL
    - previousRevolverLevel (INTEGER) NULL
    - revolverLevelActionType (INTEGER) NULL

## Table: customer_spend_report
  Table: customer_spend_report
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - customer_id (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - statement_customer_mapping_fkeys (JSON) NULL
    - statement_notification (INTEGER) NULL
    - statement_date_mmyyyy (VARCHAR(20) COLLATE "utf8mb4_unicode_ci") NULL
    - spend_report_file_name (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - business_entity_fkeys (JSON) NULL

## Table: customer_sub_limit_mapping
  Table: customer_sub_limit_mapping
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - allowedLimit (DOUBLE) NULL
    - customerFkey (BIGINT) NULL
    - subLimitType (VARCHAR(255)) NULL

## Table: customer_trail
  Table: customer_trail
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - entityId (VARCHAR(255)) NULL
    - timestamp (DATETIME) NULL
    - updateType (VARCHAR(255)) NULL
    - updatedTo (VARCHAR(510)) NULL
    - externalTransactionId (VARCHAR(255)) NULL
    - updateAction (VARCHAR(255)) NULL
    - business_entity_key (BIGINT) NULL
    - meta_data (JSON) NULL

## Table: da_ds1_snapshot
  Table: da_ds1_snapshot
    - pkey (BIGINT) NOT NULL
    - created (DATETIME) NULL
    - entity_pkey (BIGINT) NOT NULL
    - int_acc (DECIMAL(12, 2)) NULL

## Table: daily_accrual
  Table: daily_accrual
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - active (BIT) NULL
    - balanceCreditAmount (DOUBLE) NULL
    - bucketCustomerMappingPkey (BIGINT) NULL
    - creditAmount (DOUBLE) NULL
    - entityPkey (BIGINT) NULL
    - interestAccuredDaily (DOUBLE) NULL
    - interestChargedDaily (DOUBLE) NULL
    - interestWaivedDaily (DOUBLE) NULL
    - interstRate (DOUBLE) NULL
    - totalInterestCharged (DOUBLE) NULL
    - totalInterestWaived (DOUBLE) NULL
    - txnPkey (BIGINT) NULL

## Table: dd_rule
  Table: dd_rule
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - card_level (INTEGER) NULL
    - company_profile (INTEGER) NULL
    - credit_loan_limit (DOUBLE) NULL
    - entity_fkey (BIGINT) NULL
    - from_residual_income (DOUBLE) NULL
    - from_credit_score (INTEGER) NULL
    - metro_multiples_earnings_limit (DOUBLE) NULL
    - metro_rent_spend (DOUBLE) NULL
    - metro_spend (DOUBLE) NULL
    - non_metro_rent_spend (DOUBLE) NULL
    - non_metro_spend (DOUBLE) NULL
    - nonmetro_multiples_earnings_limit (DOUBLE) NULL
    - pincode_ranges (VARCHAR(255)) NULL
    - to_residual_income (DOUBLE) NULL
    - to_credit_score (INTEGER) NULL

## Table: default_values
  Table: default_values
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - acquirerCountryCode (VARCHAR(255)) NULL
    - acquiringBin (VARCHAR(255)) NULL
    - amount (VARCHAR(255)) NULL
    - businessApplicationId (VARCHAR(255)) NULL
    - city (VARCHAR(255)) NULL
    - country (VARCHAR(255)) NULL
    - county (VARCHAR(255)) NULL
    - feeProgramIndicator (VARCHAR(255)) NULL
    - idCode (VARCHAR(255)) NULL
    - merchantCategoryCode (VARCHAR(255)) NULL
    - motoECIIndicator (VARCHAR(255)) NULL
    - name (VARCHAR(255)) NULL
    - panEntryMode (VARCHAR(255)) NULL
    - posConditionCode (VARCHAR(255)) NULL
    - recipientName (VARCHAR(255)) NULL
    - recipientPrimaryAccountNumber (VARCHAR(255)) NULL
    - referenceNumber (VARCHAR(255)) NULL
    - retrievalReferenceNumber (VARCHAR(255)) NULL
    - secondaryId (VARCHAR(255)) NULL
    - senderAccountNumber (VARCHAR(255)) NULL
    - senderAddress (VARCHAR(255)) NULL
    - senderCity (VARCHAR(255)) NULL
    - senderCountryCode (VARCHAR(255)) NULL
    - senderName (VARCHAR(255)) NULL
    - senderReference (VARCHAR(255)) NULL
    - senderStateCode (VARCHAR(255)) NULL
    - sourceOfFundsCode (VARCHAR(255)) NULL
    - state (VARCHAR(255)) NULL
    - systemsTraceAuditNumber (VARCHAR(255)) NULL
    - tenant (VARCHAR(255)) NULL
    - terminalId (VARCHAR(255)) NULL
    - transactionCurrencyCode (VARCHAR(255)) NULL
    - transactionFeeAmt (VARCHAR(255)) NULL
    - transactionIdentifier (VARCHAR(255)) NULL
    - type (VARCHAR(255)) NULL
    - zipCode (VARCHAR(255)) NULL

## Table: dispute
  Table: dispute
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - amount (DOUBLE) NULL
    - description (TEXT) NULL
    - disputeRef (VARCHAR(255)) NULL
    - disputeType (INTEGER) NULL
    - entityId (VARCHAR(255)) NULL
    - extTxnId (VARCHAR(255)) NULL
    - reason (VARCHAR(255)) NULL
    - status (INTEGER) NULL
    - url (VARCHAR(255)) NULL
    - acceptedAmount (DOUBLE) NULL
    - handling_type (VARCHAR(20)) NULL
    - parent_dispute (BIGINT) NULL
    - reversedInterest (DOUBLE) NULL
    - refundReversalAmount (DOUBLE) NULL
    - adjustedDisputeAfterReversalOrRefund (DOUBLE) NULL
    - transactionAmount (DOUBLE) NULL
    - isDisputeFeeReversalNeeded (TINYINT) NULL

## Table: dispute_trail
  Table: dispute_trail
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - customer_fkey (BIGINT) NULL
    - reference_id (VARCHAR(255)) NULL
    - dispute_reference_id (VARCHAR(255)) NULL
    - txn_type (VARCHAR(255)) NULL
    - action (VARCHAR(255)) NULL
    - amount (DOUBLE) NULL

## Table: dispute_transaction
  Table: dispute_transaction
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - amount (DOUBLE) NULL
    - description (TEXT) NULL
    - dispute_ref (VARCHAR(100)) NOT NULL
    - entity_id (VARCHAR(255)) NULL
    - reason (TEXT) NULL
    - status (VARCHAR(100)) NULL
    - txn_ref (BIGINT) NULL
    - type (VARCHAR(100)) NULL
    - extTxnId (VARCHAR(100)) NULL
    - updated (BIT) NULL
    - url (VARCHAR(255)) NULL
    - url2 (VARCHAR(255)) NULL
    - dispute_type (INTEGER) NULL
    - bus_ent_fkey (BIGINT) NULL

## Table: dpd_history
  Table: dpd_history
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - customer_fkey (BIGINT) NULL
    - dpd (BIGINT) NULL
    - month (VARCHAR(255)) NULL
    - year (VARCHAR(255)) NULL
    - dpd_status (INTEGER) NULL
    - updated_date (DATE) NULL

## Table: driver
  Table: driver
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - address1 (VARCHAR(255)) NULL
    - address2 (VARCHAR(255)) NULL
    - batchNumber (VARCHAR(255)) NULL
    - businessId (VARCHAR(255)) NULL
    - city (VARCHAR(255)) NULL
    - contactNumber (VARCHAR(255)) NULL
    - country (VARCHAR(255)) NULL
    - dob (DATETIME) NULL
    - email (VARCHAR(255)) NULL
    - firstName (VARCHAR(255)) NULL
    - gender (INTEGER) NULL
    - idNumber (VARCHAR(255)) NULL
    - idType (VARCHAR(255)) NULL
    - kitNumber (VARCHAR(255)) NULL
    - lastName (VARCHAR(255)) NULL
    - licenseNumber (VARCHAR(255)) NULL
    - licensePath (VARCHAR(255)) NULL
    - photoPath (VARCHAR(255)) NULL
    - state (VARCHAR(255)) NULL
    - title (VARCHAR(255)) NULL
    - zipCode (INTEGER) NULL

## Table: dynamic_fee_config
  Table: dynamic_fee_config
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - name (VARCHAR(255)) NULL
    - type (VARCHAR(255)) NULL
    - entity_id (VARCHAR(255)) NULL
    - ext_txn_id (VARCHAR(255)) NULL
    - card_category (VARCHAR(255)) NULL
    - fee_type (VARCHAR(255)) NULL
    - data_blocks_config (TEXT) NULL
    - rule_expression (TEXT) NULL
    - transaction_matcher (TEXT) NULL
    - parent_entity_id (VARCHAR(255)) NULL
    - expiration_date (DATETIME) NULL
    - is_active (TINYINT) NULL
    - status (VARCHAR(255)) NULL
    - latest_validation_info (VARCHAR(255)) NULL
    - expiration_date_template (VARCHAR(255)) NULL
    - match_type (VARCHAR(255)) NULL
    - sub_transaction_type_for_fee_action (VARCHAR(255)) NULL
    - transaction_type_for_fee_reversal (VARCHAR(255)) NULL
    - description_template (VARCHAR(255)) NULL
    - transaction_type_for_fee_action (VARCHAR(255)) NULL

## Table: ecollect_config
  Table: ecollect_config
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - beneficiaryAccount (VARCHAR(255)) NULL
    - beneficiaryIMPSCode (VARCHAR(255)) NULL
    - beneficiaryName (VARCHAR(255)) NULL
    - business (VARCHAR(255)) NULL
    - ecollectCode (VARCHAR(255)) NULL
    - impsEnabled (VARCHAR(255)) NULL
    - product (VARCHAR(255)) NULL
    - senderAccount (VARCHAR(255)) NULL
    - senderAccountIMPSCode (VARCHAR(255)) NULL
    - senderAccountName (VARCHAR(255)) NULL
    - customerId (VARCHAR(255)) NULL
    - impsServiceUrl (VARCHAR(255)) NULL
    - senderAccountIFSCCode (VARCHAR(255)) NULL
    - transferType (VARCHAR(255)) NULL

## Table: employment_info
  Table: employment_info
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - entityId (VARCHAR(255)) NULL
    - employmentIndustry (VARCHAR(255)) NULL
    - employmentType (VARCHAR(255)) NULL
    - employerName (VARCHAR(255)) NULL
    - employerAddress1 (VARCHAR(255)) NULL
    - employerAddress2 (VARCHAR(255)) NULL
    - employerAddress3 (VARCHAR(255)) NULL
    - employerAddress4 (VARCHAR(255)) NULL
    - income (DOUBLE) NULL

## Table: emv_card_type
  Table: emv_card_type
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - cardVersion (VARCHAR(255)) NULL
    - cryptoVersionNumber (VARCHAR(255)) NULL
    - cvrDecline (VARCHAR(255)) NULL
    - tvrDecline (VARCHAR(255)) NULL
    - type (VARCHAR(255)) NULL
    - generateARPC (BIT) NULL
    - offlineEnabled (BIT) NULL

## Table: entity_config_override
  Table: entity_config_override
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - type (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - value (BIGINT) NULL
    - entity_customer (BIGINT) NULL
    - FOREIGN KEY (entity_customer) REFERENCES business_entity(pkey)

## Table: entity_document_registry
  Table: entity_document_registry
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - entity_id (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - document_type (VARCHAR(50) COLLATE "utf8mb4_unicode_ci") NULL
    - document_path (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - document_id (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - document_level (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL

## Table: entity_limit
  Table: entity_limit
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - currentMonth (DOUBLE) NULL
    - currentWeek (DOUBLE) NULL
    - currentYear (DOUBLE) NULL
    - entity_pkey (BIGINT) NULL
    - entity (BIGINT) NULL
    - FOREIGN KEY (entity_pkey) REFERENCES business_entity(pkey)

## Table: entity_property_history
  Table: entity_property_history
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(64) COLLATE "utf8mb4_unicode_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(64) COLLATE "utf8mb4_unicode_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - customer_fkey (BIGINT) NOT NULL
    - property (VARCHAR(64) COLLATE "utf8mb4_unicode_ci") NULL
    - updated_property (VARCHAR(64) COLLATE "utf8mb4_unicode_ci") NULL
    - existing_property (VARCHAR(64) COLLATE "utf8mb4_unicode_ci") NULL
    - property_meta_data (JSON) NULL

## Table: exceptional_list
  Table: exceptional_list
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - acceptorId (VARCHAR(255)) NULL
    - preAuthorized (BIT) NULL
    - terminalId (VARCHAR(255)) NULL
    - terminalNameLocation (VARCHAR(255)) NULL
    - validUpto (DATETIME) NULL
    - kit_fkey (BIGINT) NULL
    - acquirerId (VARCHAR(255)) NULL
    - txnCount (INTEGER) NULL
    - txnCountUsed (INTEGER) NULL
    - byPassLimits (BIT) NULL
    - enhancedLimit (DOUBLE) NULL
    - currency (VARCHAR(10)) NULL
    - FOREIGN KEY (kit_fkey) REFERENCES kit(pkey)

## Table: external_transaction_req
  Table: external_transaction_req
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - entityId (VARCHAR(255)) NULL
    - extTxnId (VARCHAR(255)) NULL
    - intTxnId (VARCHAR(255)) NULL
    - status (VARCHAR(256)) NULL

## Table: failed_transaction
  Table: failed_transaction
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - acquirer_country_code (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - acquirer_id (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - amount (DOUBLE) NULL
    - auth_code (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - bank_tid (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - bill_ref_no (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - combinedTxnRef (BIGINT) NULL
    - conversionRate (DOUBLE) NULL
    - convertedAmount (DOUBLE) NULL
    - description (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - entityId (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - ext_txn_id (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - from_wallet (BIGINT) NULL
    - fromWalletBalance (DOUBLE) NULL
    - kit_no (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - mcc (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - network_type (TINYINT) NULL
    - original_txn_id (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - otherPartyBusiness (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - otherPartyId (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - otherPartyName (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - rrn (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - sor_txn_id (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - stan (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - txn_sub_category (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - terminal_id (BIGINT) NULL
    - to_wallet (BIGINT) NULL
    - toWalletBalance (DOUBLE) NULL
    - transactionAmount (DOUBLE) NULL
    - transaction_currency_code (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - transaction_date (DATETIME) NULL
    - transactionFees (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - tx_status (TINYINT) NULL
    - tx_ref (BIGINT) NULL
    - transaction_currency_string_code (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - txnOrigin (TINYINT) NULL
    - txnType (SMALLINT) NULL
    - wallet (BIGINT) NULL
    - errorCode (VARCHAR(15) COLLATE "utf8mb4_unicode_ci") NULL

## Table: favorites
  Table: favorites
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - amount (DOUBLE) NULL
    - fromEntityId (VARCHAR(255)) NULL
    - operatorCode (INTEGER) NULL
    - toContactNo (VARCHAR(255)) NULL
    - toEntityId (VARCHAR(255)) NULL
    - txnType (INTEGER) NULL

## Table: fee
  Table: fee
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - description (VARCHAR(255)) NULL
    - fee_name (VARCHAR(255)) NULL
    - is_tax (BIT) NULL

## Table: fee_cardtype_mapping
  Table: fee_cardtype_mapping
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - card_type (BIGINT) NULL
    - default_fee_mapping (BIGINT) NULL
    - fee_event_mapping (BIGINT) NULL
    - FOREIGN KEY (card_type) REFERENCES card_type(pkey)
    - FOREIGN KEY (fee_event_mapping) REFERENCES fee_event_mapping(pkey)
    - FOREIGN KEY (default_fee_mapping) REFERENCES fee_master_config(pkey)

## Table: fee_draft
  Table: fee_draft
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - entity_id (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - external_transaction_id (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - parent_external_transaction_id (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - transaction_amount (DOUBLE) NULL
    - sub_transaction_type (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - description (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL

## Table: fee_event_mapping
  Table: fee_event_mapping
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - event_type (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - fee_type (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL

## Table: fee_group_config
  Table: fee_group_config
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - expiry_date (DATETIME) NULL
    - group_id (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - group_name (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - status (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL

## Table: fee_group_mapping
  Table: fee_group_mapping
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - group_id (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - default_fee_mapping (BIGINT) NULL
    - fee_type (BIGINT) NULL
    - FOREIGN KEY (fee_type) REFERENCES fee_event_mapping(pkey)
    - FOREIGN KEY (default_fee_mapping) REFERENCES fee_master_config(pkey)

## Table: fee_limit
  Table: fee_limit
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - amount (DOUBLE) NULL
    - is_absolute (BIT) NULL
    - lower_bound (DOUBLE) NULL
    - upper_bound (DOUBLE) NULL
    - fee_key (BIGINT) NULL
    - FOREIGN KEY (fee_key) REFERENCES fee(pkey)

## Table: fee_master_config
  Table: fee_master_config
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - fee_name (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - fee_type (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - fee_parameter (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - fee_frequency (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - fee_value_id (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - absolute_type (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - range_type (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - fee_description (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - fee_sub_type (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - rule_name (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL

## Table: fee_transaction
  Table: fee_transaction
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - amount (DOUBLE) NULL
    - description (VARCHAR(255)) NULL
    - parent_txn_id (BIGINT) NULL
    - txn_type (INTEGER) NULL
    - fromWallet_pkey (BIGINT) NULL
    - toWallet_pkey (BIGINT) NULL
    - FOREIGN KEY (toWallet_pkey) REFERENCES wallet(pkey)
    - FOREIGN KEY (fromWallet_pkey) REFERENCES wallet(pkey)

## Table: fee_value_config
  Table: fee_value_config
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - fee_value_id (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - percentage_value (DOUBLE) NULL
    - fees (DOUBLE) NULL
    - min_fees (DOUBLE) NULL
    - max_fees (DOUBLE) NULL
    - min_amount (DOUBLE) NULL
    - max_Amount (DOUBLE) NULL
    - from_range (INTEGER) NULL
    - to_range (INTEGER) NULL

## Table: fee_waiver_log
  Table: fee_waiver_log
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - waiver_amount (DOUBLE) NOT NULL
    - fee_transaction_id (VARCHAR(255)) NOT NULL
    - dynamic_fee_config_fkey (BIGINT) NULL
    - customer_fkey (BIGINT) NULL
    - card_category (VARCHAR(255)) NULL
    - fee_type (VARCHAR(255)) NULL
    - fee_amount (DOUBLE) NULL
    - description (VARCHAR(255)) NULL
    - FOREIGN KEY (customer_fkey) REFERENCES business_entity(pkey)
    - FOREIGN KEY (dynamic_fee_config_fkey) REFERENCES dynamic_fee_config(pkey)

## Table: flyway_schema_history
  Table: flyway_schema_history
    - installed_rank (INTEGER) NOT NULL
    - version (VARCHAR(50)) NULL
    - description (VARCHAR(200)) NOT NULL
    - type (VARCHAR(20)) NOT NULL
    - script (VARCHAR(1000)) NOT NULL
    - checksum (INTEGER) NULL
    - installed_by (VARCHAR(100)) NOT NULL
    - installed_on (TIMESTAMP) NOT NULL
    - execution_time (INTEGER) NOT NULL
    - success (TINYINT) NOT NULL

## Table: forex_config
  Table: forex_config
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - parent_bank_name (VARCHAR(255)) NULL
    - exchg_rate (DOUBLE) NULL
    - description (VARCHAR(255)) NULL
    - dest_crncy (VARCHAR(255)) NULL
    - dest_crncy_cde (INTEGER) NULL
    - src_crncy (VARCHAR(255)) NULL
    - src_crncy_cde (INTEGER) NULL
    - sell_exchg_rate (DOUBLE) NULL
    - ask_rate (DOUBLE) NULL
    - bid_rate (DOUBLE) NULL

## Table: forex_config_archive
  Table: forex_config_archive
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - parent_bank_name (VARCHAR(255)) NULL
    - exchg_rate (DOUBLE) NULL
    - description (VARCHAR(255)) NULL
    - dest_crncy (VARCHAR(255)) NULL
    - dest_crncy_cde (INTEGER) NULL
    - original_pkey (BIGINT) NULL
    - src_crncy (VARCHAR(255)) NULL
    - src_crncy_cde (INTEGER) NULL
    - sell_exchg_rate (DOUBLE) NULL
    - ask_rate (DOUBLE) NULL
    - bid_rate (DOUBLE) NULL

## Table: forex_cr_config
  Table: forex_cr_config
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - parent_bank_name (VARCHAR(255)) NULL
    - exchg_rate (DOUBLE) NULL
    - description (VARCHAR(255)) NULL
    - dest_crncy (VARCHAR(255)) NULL
    - dest_crncy_cde (INTEGER) NULL
    - sell_exchg_rate (DOUBLE) NULL
    - src_crncy (VARCHAR(255)) NULL
    - src_crncy_cde (INTEGER) NULL

## Table: forex_cr_config_archive
  Table: forex_cr_config_archive
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - parent_bank_name (VARCHAR(255)) NULL
    - exchg_rate (DOUBLE) NULL
    - description (VARCHAR(255)) NULL
    - dest_crncy (VARCHAR(255)) NULL
    - dest_crncy_cde (INTEGER) NULL
    - original_pkey (BIGINT) NULL
    - sell_exchg_rate (DOUBLE) NULL
    - src_crncy (VARCHAR(255)) NULL
    - src_crncy_cde (INTEGER) NULL

## Table: forex_exchange_config_exch_house
  Table: forex_exchange_config_exch_house
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - description (VARCHAR(255)) NULL
    - dest_crncy (VARCHAR(255)) NULL
    - dest_crncy_cde (INTEGER) NULL
    - absolute (INTEGER) NULL
    - forex_type (INTEGER) NULL
    - markup_rate (DOUBLE) NULL
    - max_amt (DOUBLE) NULL
    - max_markup (DOUBLE) NULL
    - mcc (VARCHAR(255)) NULL
    - min_amt (DOUBLE) NULL
    - min_markup (DOUBLE) NULL
    - src_crncy (VARCHAR(255)) NULL
    - src_crncy_cde (INTEGER) NULL
    - txn_type (INTEGER) NULL
    - channel_fkey (BIGINT) NULL
    - valid_from (DATE) NULL
    - valid_to (DATE) NULL
    - entity_fkey (BIGINT) NULL
    - avoid_markup_for_txnTypes (VARCHAR(255)) NULL
    - FOREIGN KEY (channel_fkey) REFERENCES channel(pkey)

## Table: forex_ibr_slab_config
  Table: forex_ibr_slab_config
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - buy_slab_rate (DOUBLE) NULL
    - currency (VARCHAR(255)) NULL
    - max_amount (DOUBLE) NULL
    - min_amount (DOUBLE) NULL
    - sell_slab_rate (DOUBLE) NULL
    - original_pkey (BIGINT) NULL
    - destination_currency (VARCHAR(50)) NULL
    - rate_type (VARCHAR(50)) NULL

## Table: forex_transaction
  Table: forex_transaction
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - amount (DOUBLE) NULL
    - bankName (VARCHAR(255)) NULL
    - conversionRate (DOUBLE) NULL
    - conversionRateDateTime (DATETIME) NULL
    - conversionRatePkey (BIGINT) NULL
    - convertedAmount (DOUBLE) NULL
    - corporate (VARCHAR(255)) NULL
    - description (VARCHAR(255)) NULL
    - destinationCrncyCode (INTEGER) NULL
    - destinationCurrency (VARCHAR(255)) NULL
    - forexType (INTEGER) NULL
    - fromTxnId (BIGINT) NULL
    - markUpApplied (DOUBLE) NULL
    - markUpRate (DOUBLE) NULL
    - markUpRateDateTime (DATETIME) NULL
    - markUpRateKey (BIGINT) NULL
    - markUpType (INTEGER) NOT NULL
    - serviceTax (DOUBLE) NULL
    - serviceTaxPercentage (DOUBLE) NULL
    - sourceCrncyCode (INTEGER) NULL
    - sourceCurrency (VARCHAR(255)) NULL
    - toTxnId (BIGINT) NULL
    - from_transaction_fkey (BIGINT) NULL
    - to_transaction_fkey (BIGINT) NULL
    - transactionAmount (DOUBLE) NULL
    - transactionCurrencyCode (VARCHAR(255)) NULL
    - transactionFee (DOUBLE) NULL
    - appliedConversionRate (DOUBLE) NULL
    - discountPaise (VARCHAR(25)) NULL
    - originalConversionRate (DOUBLE) NULL
    - rateType (VARCHAR(255)) NULL
    - tcsRate (DOUBLE) NULL
    - tcsAmount (DOUBLE) NULL
    - FOREIGN KEY (from_transaction_fkey) REFERENCES transaction(pkey)
    - FOREIGN KEY (to_transaction_fkey) REFERENCES transaction(pkey)

## Table: frm_acknowledgement_trial
  Table: frm_acknowledgement_trial
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (TINYINT) NULL
    - version (BIGINT) NULL
    - host_id (VARCHAR(255)) NOT NULL
    - sys_time (VARCHAR(255)) NOT NULL
    - event_id (VARCHAR(255)) NOT NULL
    - trans_date (VARCHAR(255)) NULL
    - msg_type (VARCHAR(255)) NOT NULL
    - cust_id (VARCHAR(255)) NOT NULL
    - card_no (VARCHAR(255)) NOT NULL
    - proc_code (VARCHAR(255)) NOT NULL
    - trans_amount (DOUBLE) NULL
    - response_code (VARCHAR(255)) NOT NULL
    - card_type_flg (VARCHAR(255)) NOT NULL
    - txn_crncy_code (VARCHAR(255)) NOT NULL
    - channel (VARCHAR(255)) NOT NULL
    - succ_fail_flag (VARCHAR(255)) NOT NULL
    - merchant_name (VARCHAR(255)) NOT NULL
    - merchant_id (VARCHAR(255)) NOT NULL
    - terminal_id (VARCHAR(255)) NOT NULL
    - pos_entry_mode (VARCHAR(255)) NOT NULL
    - country_code (VARCHAR(255)) NOT NULL
    - card_bin_num (VARCHAR(255)) NOT NULL
    - partner (VARCHAR(255)) NOT NULL

## Table: fss_merchant_data_req_res
  Table: fss_merchant_data_req_res
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - accountIdentifier (VARCHAR(255)) NULL
    - amount (VARCHAR(255)) NULL
    - bin (VARCHAR(255)) NULL
    - cardExpDate (VARCHAR(255)) NULL
    - currency (VARCHAR(255)) NULL
    - date (VARCHAR(255)) NULL
    - ipAddress (VARCHAR(255)) NULL
    - kitNumber (VARCHAR(255)) NULL
    - last4 (VARCHAR(255)) NULL
    - merchantAcqBin (VARCHAR(255)) NULL
    - merchantCountry (VARCHAR(255)) NULL
    - merchantId (VARCHAR(255)) NULL
    - merchantName (VARCHAR(255)) NULL
    - merchantUrl (VARCHAR(255)) NULL
    - notifyCallErrorMsg (VARCHAR(255)) NULL
    - notifyCallSuccess (BIT) NULL
    - otp (VARCHAR(255)) NULL
    - productCode (VARCHAR(255)) NULL
    - recurringExpiry (VARCHAR(255)) NULL
    - recurringFrequency (VARCHAR(255)) NULL
    - txnType (VARCHAR(255)) NULL
    - uniqueRefNo (VARCHAR(255)) NULL

## Table: fss_reg_req_res
  Table: fss_reg_req_res
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - accountId (VARCHAR(255)) NULL
    - action (VARCHAR(255)) NULL
    - brand (VARCHAR(255)) NULL
    - cardHolderName (VARCHAR(255)) NULL
    - cardNumberEnc (VARCHAR(255)) NULL
    - cardStatus (VARCHAR(255)) NULL
    - cardExpiryDate (VARCHAR(255)) NULL
    - dcmsREFID (VARCHAR(255)) NULL
    - ecomStatus (VARCHAR(255)) NULL
    - encValue (VARCHAR(255)) NULL
    - contactNo (VARCHAR(255)) NULL
    - response (VARCHAR(255)) NULL
    - status (VARCHAR(255)) NULL
    - tenant (VARCHAR(255)) NULL
    - tnxDate (VARCHAR(255)) NULL
    - udf1 (VARCHAR(255)) NULL
    - kitNo (VARCHAR(255)) NULL
    - udf3 (VARCHAR(255)) NULL
    - resultCode (VARCHAR(255)) NULL

## Table: fund_transfer_configuration
  Table: fund_transfer_configuration
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - from_account_no (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - fund_transfer_type (INTEGER) NULL
    - transaction_type (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - fund_transfer_version (INTEGER) NULL
    - fund_transfer_channel (VARCHAR(100)) NULL
    - fund_transfer_code (VARCHAR(100)) NULL
    - account_payment_category (INTEGER) NULL
    - narration (VARCHAR(255)) NULL

## Table: fund_transfers
  Table: fund_transfers
    - pkey (BIGINT) NOT NULL
    - created (TIMESTAMP) NULL
    - creator (VARCHAR(50)) NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(50)) NULL
    - version (INTEGER) NULL
    - deleted (BIT) NULL
    - fromEntityId (VARCHAR(50)) NULL
    - toEntityId (VARCHAR(50)) NULL
    - fromProductId (VARCHAR(50)) NULL
    - description (VARCHAR(50)) NULL
    - amount (DOUBLE) NULL
    - transactionFees (DOUBLE) NULL
    - externalTransactionId (VARCHAR(50)) NULL
    - txnId (VARCHAR(50)) NULL
    - businessType (VARCHAR(50)) NULL
    - business (VARCHAR(50)) NULL
    - beneficiaryAccount (VARCHAR(50)) NULL
    - beneficiaryAccountType (VARCHAR(50)) NULL
    - beneficiaryIfsc (VARCHAR(50)) NULL
    - fundTransferBank (VARCHAR(50)) NULL
    - fromTenant (VARCHAR(50)) NULL
    - toTenant (VARCHAR(50)) NULL
    - exceptions (VARCHAR(1024)) NULL
    - message (VARCHAR(512)) NULL
    - transactionCurrency (VARCHAR(10)) NULL
    - transactionType (INTEGER) NULL
    - transactionOrigin (INTEGER) NULL
    - txnStatus (INTEGER) NULL
    - retryCount (INTEGER) NULL

## Table: fundpost_authorization_message
  Table: fundpost_authorization_message
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - acqInstId (VARCHAR(255)) NULL
    - amount (VARCHAR(255)) NULL
    - authCode (VARCHAR(255)) NULL
    - cardHolderBillingCurrencyCode (VARCHAR(255)) NULL
    - cardNumber (VARCHAR(255)) NULL
    - crdr (VARCHAR(255)) NULL
    - dateTimeTransaction (VARCHAR(255)) NULL
    - ext_txn_id (VARCHAR(255)) NULL
    - issInstId (VARCHAR(255)) NULL
    - kit (VARCHAR(255)) NULL
    - mcc (VARCHAR(255)) NULL
    - networkType (VARCHAR(255)) NULL
    - originalRrn (VARCHAR(255)) NULL
    - originalStan (VARCHAR(255)) NULL
    - originalTxnDate (VARCHAR(255)) NULL
    - originatorId (VARCHAR(255)) NULL
    - originatorLocation (VARCHAR(255)) NULL
    - originatorName (VARCHAR(255)) NULL
    - reason (VARCHAR(255)) NULL
    - rrn (VARCHAR(255)) NULL
    - settlementCurrencyCode (VARCHAR(255)) NULL
    - stan (VARCHAR(255)) NULL
    - status (INTEGER) NULL
    - terminalId (VARCHAR(255)) NULL
    - txnCurrencyCode (VARCHAR(255)) NULL
    - txnDate (VARCHAR(255)) NULL

## Table: fundpost_response_message
  Table: fundpost_response_message
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - acqInstId (VARCHAR(255)) NULL
    - amount (VARCHAR(255)) NULL
    - authCode (VARCHAR(255)) NULL
    - cardHolderBillingCurrencyCode (VARCHAR(255)) NULL
    - cardNumber (VARCHAR(255)) NULL
    - crdr (VARCHAR(255)) NULL
    - dateTimeTransaction (VARCHAR(255)) NULL
    - ext_txn_id (VARCHAR(255)) NULL
    - issInstId (VARCHAR(255)) NULL
    - kit (VARCHAR(255)) NULL
    - mcc (VARCHAR(255)) NULL
    - networkType (VARCHAR(255)) NULL
    - originalRrn (VARCHAR(255)) NULL
    - originalStan (VARCHAR(255)) NULL
    - originalTxnDate (VARCHAR(255)) NULL
    - originatorId (VARCHAR(255)) NULL
    - originatorLocation (VARCHAR(255)) NULL
    - originatorName (VARCHAR(255)) NULL
    - reason (VARCHAR(255)) NULL
    - rrn (VARCHAR(255)) NULL
    - settlementCurrencyCode (VARCHAR(255)) NULL
    - stan (VARCHAR(255)) NULL
    - status (INTEGER) NULL
    - terminalId (VARCHAR(255)) NULL
    - txnCurrencyCode (VARCHAR(255)) NULL
    - txnDate (VARCHAR(255)) NULL

## Table: funds_request
  Table: funds_request
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - amount (DOUBLE) NULL
    - businessEntityId (VARCHAR(255)) NULL
    - businessId (VARCHAR(255)) NULL
    - businessType (VARCHAR(255)) NULL
    - description (VARCHAR(255)) NULL
    - fromEntityId (VARCHAR(255)) NULL
    - fromProductId (VARCHAR(255)) NULL
    - fundRequestNumber (BIGINT) NULL
    - productId (VARCHAR(255)) NULL
    - status (INTEGER) NULL
    - toEntityId (VARCHAR(255)) NULL
    - transactionOrigin (VARCHAR(255)) NULL
    - transactionType (VARCHAR(255)) NULL
    - yapcode (INTEGER) NULL
    - transaction_split_fkey (BIGINT) NULL
    - FOREIGN KEY (transaction_split_fkey) REFERENCES transaction_split(pkey)

## Table: fx_customer_data
  Table: fx_customer_data
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - applicationDate (VARCHAR(255)) NULL
    - cityOfBirth (VARCHAR(255)) NULL
    - countryOfBirth (VARCHAR(255)) NULL
    - countryOfTaxResidence (VARCHAR(255)) NULL
    - countryOfTravel (VARCHAR(255)) NULL
    - fatherName (VARCHAR(255)) NULL
    - identificationType (VARCHAR(255)) NULL
    - motherMaidenName (VARCHAR(255)) NULL
    - passportExpiryDate (VARCHAR(255)) NULL
    - passportIssueDate (VARCHAR(255)) NULL
    - passportIssuedAt (VARCHAR(255)) NULL
    - pot (VARCHAR(255)) NULL
    - taxDeclaration (VARCHAR(255)) NULL
    - taxINumber (VARCHAR(255)) NULL
    - travelAddField1 (VARCHAR(255)) NULL
    - travelAddField10 (VARCHAR(255)) NULL
    - travelAddField2 (VARCHAR(255)) NULL
    - travelAddField3 (VARCHAR(255)) NULL
    - travelAddField4 (VARCHAR(255)) NULL
    - travelAddField5 (VARCHAR(255)) NULL
    - travelAddField6 (VARCHAR(255)) NULL
    - travelAddField7 (VARCHAR(255)) NULL
    - travelAddField8 (VARCHAR(255)) NULL
    - travelAddField9 (VARCHAR(255)) NULL
    - travelDuration (VARCHAR(255)) NULL
    - travelType (VARCHAR(255)) NULL
    - customer_fkey (BIGINT) NULL
    - customerCategory (VARCHAR(255)) NULL
    - nationality (VARCHAR(255)) NULL
    - nomineeName (VARCHAR(255)) NULL
    - nomineeRelationShip (VARCHAR(255)) NULL
    - passportType (VARCHAR(255)) NULL
    - tripEndDate (VARCHAR(255)) NULL
    - tripStartDate (VARCHAR(255)) NULL
    - passportNo (VARCHAR(100)) NULL
    - FOREIGN KEY (customer_fkey) REFERENCES business_entity(pkey)

## Table: fx_customer_data_archive
  Table: fx_customer_data_archive
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - applicationDate (VARCHAR(255)) NULL
    - cityOfBirth (VARCHAR(255)) NULL
    - countryOfBirth (VARCHAR(255)) NULL
    - countryOfTaxResidence (VARCHAR(255)) NULL
    - countryOfTravel (VARCHAR(255)) NULL
    - customerCategory (VARCHAR(255)) NULL
    - fatherName (VARCHAR(255)) NULL
    - identificationType (VARCHAR(255)) NULL
    - motherMaidenName (VARCHAR(255)) NULL
    - nationality (VARCHAR(255)) NULL
    - nomineeName (VARCHAR(255)) NULL
    - nomineeRelationShip (VARCHAR(255)) NULL
    - originalPkey (BIGINT) NULL
    - passportExpiryDate (VARCHAR(255)) NULL
    - passportIssueDate (VARCHAR(255)) NULL
    - passportIssuedAt (VARCHAR(255)) NULL
    - passportType (VARCHAR(255)) NULL
    - pot (VARCHAR(255)) NULL
    - taxDeclaration (VARCHAR(255)) NULL
    - taxINumber (VARCHAR(255)) NULL
    - travelAddField1 (VARCHAR(255)) NULL
    - travelAddField10 (VARCHAR(255)) NULL
    - travelAddField2 (VARCHAR(255)) NULL
    - travelAddField3 (VARCHAR(255)) NULL
    - travelAddField4 (VARCHAR(255)) NULL
    - travelAddField5 (VARCHAR(255)) NULL
    - travelAddField6 (VARCHAR(255)) NULL
    - travelAddField7 (VARCHAR(255)) NULL
    - travelAddField8 (VARCHAR(255)) NULL
    - travelAddField9 (VARCHAR(255)) NULL
    - travelDuration (VARCHAR(255)) NULL
    - travelType (VARCHAR(255)) NULL
    - tripEndDate (VARCHAR(255)) NULL
    - tripStartDate (VARCHAR(255)) NULL
    - customer_fkey (BIGINT) NULL
    - passportNo (VARCHAR(100)) NULL

## Table: fx_deal_booking_archive
  Table: fx_deal_booking_archive
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - txn_amount (DOUBLE) NULL
    - current_balance (DOUBLE) NULL
    - current_status (INTEGER) NULL
    - previous_balance (DOUBLE) NULL
    - previous_status (INTEGER) NULL
    - txn_ref (VARCHAR(255)) NULL
    - fx_deal_fkey (BIGINT) NULL
    - FOREIGN KEY (fx_deal_fkey) REFERENCES fx_dealbooking(pkey)

## Table: fx_dealbooking
  Table: fx_dealbooking
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - accno (VARCHAR(255)) NULL
    - branchuserid (VARCHAR(255)) NULL
    - branchusername (VARCHAR(255)) NULL
    - businesssegment (VARCHAR(255)) NULL
    - cbsrefno (VARCHAR(255)) NULL
    - comments (VARCHAR(255)) NULL
    - currencypair (VARCHAR(255)) NULL
    - currentbalance (DOUBLE) NULL
    - custbuysell (VARCHAR(255)) NULL
    - customercode (VARCHAR(255)) NULL
    - customerid (VARCHAR(255)) NULL
    - customername (VARCHAR(255)) NULL
    - dealtype (VARCHAR(255)) NULL
    - fcamt (VARCHAR(255)) NULL
    - groupcode (VARCHAR(255)) NULL
    - homebranch (VARCHAR(255)) NULL
    - iseefc (VARCHAR(255)) NULL
    - maturitydate (VARCHAR(255)) NULL
    - maturitystatus (VARCHAR(255)) NULL
    - murexdealno (VARCHAR(255)) NULL
    - optiondate (VARCHAR(255)) NULL
    - outrighttimeopt (VARCHAR(255)) NULL
    - paycorrcode (VARCHAR(255)) NULL
    - previousbalance (DOUBLE) NULL
    - fcrate (VARCHAR(255)) NULL
    - reccorrcode (VARCHAR(255)) NULL
    - role (VARCHAR(255)) NULL
    - rupeeeqvt (VARCHAR(255)) NULL
    - status (INTEGER) NULL
    - tenor (VARCHAR(255)) NULL
    - totinramt (VARCHAR(255)) NULL
    - transdate (VARCHAR(255)) NULL
    - transno (VARCHAR(255)) NULL
    - transstatus (VARCHAR(255)) NULL
    - transtime (VARCHAR(255)) NULL
    - transtypedesc (VARCHAR(255)) NULL

## Table: gcm_device_binding
  Table: gcm_device_binding
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - appGuid (VARCHAR(255)) NULL
    - gcmId (VARCHAR(255)) NULL
    - mobileNumber (VARCHAR(255)) NULL
    - referenceId (VARCHAR(255)) NULL

## Table: gl_accounting_event
  Table: gl_accounting_event
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - entity_id (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - event (VARCHAR(100) COLLATE "utf8mb4_unicode_ci") NOT NULL
    - payload (TEXT COLLATE "utf8mb4_unicode_ci") NULL
    - status (VARCHAR(20) COLLATE "utf8mb4_unicode_ci") NOT NULL
    - is_customer_written_off (BIT) NULL
    - is_customer_npa (BIT) NULL
    - error_message (TEXT COLLATE "utf8mb4_unicode_ci") NULL
    - retry_count (INTEGER) NOT NULL

## Table: global_restriction
  Table: global_restriction
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - fieldName (VARCHAR(255)) NULL
    - fieldValue (DOUBLE) NULL
    - restrictionType (INTEGER) NULL

## Table: holidays
  Table: holidays
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - holiday_date (DATE) NOT NULL
    - type (VARCHAR(255)) NULL
    - holiday_name (VARCHAR(255)) NULL

## Table: html_template_config
  Table: html_template_config
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "utf8mb4_vi_0900_ai_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "utf8mb4_vi_0900_ai_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - card_type (BIGINT) NULL
    - template_name (VARCHAR(255) COLLATE "utf8mb4_vi_0900_ai_ci") NULL
    - template_content (LONGBLOB) NULL
    - FOREIGN KEY (card_type) REFERENCES card_type(pkey)

## Table: international_preference
  Table: international_preference
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - atm (INTEGER) NULL
    - contact1 (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - contact2 (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - allowed_countries (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - ecom (INTEGER) NULL
    - email1 (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - email2 (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - international (INTEGER) NULL
    - allowed_limit (DOUBLE) NULL
    - pos (INTEGER) NULL
    - customer_fkey (BIGINT) NULL
    - dcc (INTEGER) NULL
    - alias_name (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - contactless (INTEGER) NULL
    - fourth_line (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - limit_currency (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - secondary_kit_no (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - allowed_rule_fkey (BIGINT) NULL
    - disallowed_rule_fkey (BIGINT) NULL
    - locked (BIT) NULL
    - aliasName (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - allowedRuleConfiguration (BIGINT) NULL
    - contactNo1 (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - contactNo2 (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - customer (BIGINT) NULL
    - disallowedRuleConfiguration (BIGINT) NULL
    - emailAddress1 (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - emailAddress2 (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - limitCurrency (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - allowed_cash_limit (DOUBLE) NULL
    - kit_fkey (BIGINT) NULL
    - cardArtNo (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - cashLimit (DOUBLE) NULL
    - country (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - fourthLine (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - secKitNo (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - tokenization (INTEGER) NULL
    - upi (INTEGER) NULL
    - FOREIGN KEY (customer_fkey) REFERENCES business_entity(pkey)
    - FOREIGN KEY (kit_fkey) REFERENCES kit(pkey)

## Table: iso_country_currency_code
  Table: iso_country_currency_code
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - networkType (INTEGER) NULL
    - country (VARCHAR(255)) NULL
    - currencyName (VARCHAR(255)) NULL
    - decimalPoints (INTEGER) NULL
    - defaultCurrencyCode (INTEGER) NULL
    - isoCountryCode (INTEGER) NULL
    - isoCurrencyCode (INTEGER) NULL
    - isoCurrencyStringCode (VARCHAR(255)) NULL
    - threeDigitCountry (VARCHAR(255)) NULL
    - twoDigitCountry (VARCHAR(255)) NULL
    - isdCode (VARCHAR(50)) NULL

## Table: job_entity_status_trail
  Table: job_entity_status_trail
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - job_id (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - job_name (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - job_entity_status (INTEGER) NULL
    - entity_id (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - description (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - retryCount (INTEGER) NULL

## Table: job_scheduler_trail
  Table: job_scheduler_trail
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - job_name (VARCHAR(255)) NULL
    - job_start_time (DATETIME) NULL
    - job_end_time (DATETIME) NULL
    - job_status (INTEGER) NULL
    - description (VARCHAR(255)) NULL
    - business (VARCHAR(255)) NULL
    - job_id (VARCHAR(255)) NULL
    - total_records (BIGINT) NULL
    - success_count (BIGINT) NULL
    - failure_count (BIGINT) NULL

## Table: kit
  Table: kit
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - card_no (VARCHAR(255)) NULL
    - kit_no (VARCHAR(255)) NULL
    - securitycode (VARCHAR(255)) NULL
    - status (INTEGER) NULL
    - account_provider_fkey (BIGINT) NULL
    - bus_kit_fkey (BIGINT) NULL
    - merchant_fkey (BIGINT) NULL
    - holder_fkey (BIGINT) NULL
    - expiry_date (DATETIME) NULL
    - enc_card_no (LONGBLOB) NULL
    - enc_expiry_date (LONGBLOB) NULL
    - enc_security_code (LONGBLOB) NULL
    - card_type (INTEGER) NULL
    - network_type (INTEGER) NULL
    - pin_offset (VARCHAR(255)) NULL
    - pinblock (VARCHAR(255)) NULL
    - pin_offset_pos (VARCHAR(255)) NULL
    - emvCardType_pkey (BIGINT) NULL
    - branch_fkey (BIGINT) NULL
    - emboss_status (INTEGER) NULL
    - product (VARCHAR(255)) NULL
    - serial_no (VARCHAR(255)) NULL
    - description (VARCHAR(255)) NULL
    - wallet_fkey (BIGINT) NULL
    - security_code_date (DATE) NULL
    - security_code_card (VARCHAR(10)) NULL
    - security_code_card_date (DATE) NULL
    - bin (VARCHAR(10)) NULL
    - activation_date (DATE) NULL
    - encrypted_hex_card_no (VARCHAR(100)) NULL
    - awb_No (VARCHAR(255)) NULL
    - delivery_vendor (VARCHAR(255)) NULL
    - is_prism_enabled (BIT) NULL
    - prism_pinoffset (VARCHAR(50)) NULL
    - delivery_status (INTEGER) NULL
    - old_kit_no (VARCHAR(255)) NULL
    - renewal_status (VARCHAR(255)) NULL
    - renewal_description (VARCHAR(1000)) NULL
    - is_secondary (BIT) NULL
    - kmaas_encrypted_card_no (VARCHAR(510)) NULL
    - hash_card_no (VARCHAR(510)) NULL
    - FOREIGN KEY (holder_fkey) REFERENCES business_entity(pkey)
    - FOREIGN KEY (branch_fkey) REFERENCES branch(pkey)
    - FOREIGN KEY (bus_kit_fkey) REFERENCES business_kit_mapping(pkey)
    - FOREIGN KEY (account_provider_fkey) REFERENCES account_provider(pkey)
    - FOREIGN KEY (emvCardType_pkey) REFERENCES emv_card_type(pkey)
    - FOREIGN KEY (merchant_fkey) REFERENCES business_entity(pkey)
    - FOREIGN KEY (wallet_fkey) REFERENCES wallet(pkey)

## Table: kit_details
  Table: kit_details
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - kit_fkey (BIGINT) NULL
    - embossed_file_name (VARCHAR(255)) NULL
    - embossed_date (DATETIME) NULL
    - pin_file_name (VARCHAR(255)) NULL
    - pin_date (DATETIME) NULL
    - form_factor (VARCHAR(255)) NULL
    - physical_converted_date (DATETIME) NULL
    - tag_black_listed (VARCHAR(10)) NULL
    - tag_low_balance (VARCHAR(10)) NULL
    - printer_code (VARCHAR(50)) NULL
    - FOREIGN KEY (kit_fkey) REFERENCES kit(pkey)

## Table: kit_holder
  Table: kit_holder
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - kit_holder_type (INTEGER) NULL
    - kit_holder_fkey (BIGINT) NULL
    - FOREIGN KEY (kit_holder_fkey) REFERENCES business_entity(pkey)

## Table: kit_renewal
  Table: kit_renewal
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - activeFrom (DATETIME) NULL
    - expiryDate (DATETIME) NULL
    - kitNumber (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - renewalDate (DATETIME) NULL
    - renewed (BIT) NULL
    - renewedKitExpiry (DATETIME) NULL
    - status (INTEGER) NULL

## Table: kyc_details
  Table: kyc_details
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - description (VARCHAR(255)) NULL
    - expiry_date (VARCHAR(255)) NULL
    - kyc_type (VARCHAR(255)) NULL
    - registered_date (VARCHAR(255)) NULL
    - validity (VARCHAR(255)) NULL
    - businessentity_fkey (BIGINT) NULL
    - FOREIGN KEY (businessentity_fkey) REFERENCES business_entity(pkey)

## Table: last_generated_carddetail
  Table: last_generated_carddetail
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - last_generated_card_no (VARCHAR(255)) NULL
    - last_generated_kit_no (VARCHAR(255)) NULL
    - product (VARCHAR(255)) NULL
    - bin_fkey (BIGINT) NULL
    - merchant (VARCHAR(255)) NULL
    - holder (VARCHAR(255)) NULL
    - master_key (BIGINT) NULL

## Table: lien_mark
  Table: lien_mark
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - entity_id (VARCHAR(255)) NOT NULL
    - lien_amount (DOUBLE) NOT NULL
    - lien_type (VARCHAR(255)) NULL
    - txn_type (VARCHAR(255)) NULL
    - ext_txn_id (VARCHAR(255)) NULL

## Table: lien_trial
  Table: lien_trial
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (TINYINT) NULL
    - version (BIGINT) NULL
    - amount (DOUBLE) NOT NULL
    - lienType (INTEGER) NOT NULL
    - extTxnId (VARCHAR(255)) NOT NULL
    - typeName (VARCHAR(255)) NOT NULL
    - customer_fkey (BIGINT) NULL
    - req_id (VARCHAR(100)) NULL

## Table: limit_utilised
  Table: limit_utilised
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - customer_fkey (BIGINT) NULL
    - parent_fkey (BIGINT) NULL
    - last_txn_fkey (BIGINT) NULL
    - next_statement_date (DATETIME) NULL
    - limit_utilised (DOUBLE) NULL
    - FOREIGN KEY (customer_fkey) REFERENCES business_entity(pkey)
    - FOREIGN KEY (last_txn_fkey) REFERENCES transaction(pkey)
    - FOREIGN KEY (parent_fkey) REFERENCES business_entity(pkey)

## Table: limit_utilised_AUD
  Table: limit_utilised_AUD
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - customer_fkey (BIGINT) NULL
    - parent_fkey (BIGINT) NULL
    - last_txn_fkey (BIGINT) NULL
    - next_statement_date (DATETIME) NULL
    - limit_utilised (DOUBLE) NULL
    - REV (INTEGER) NOT NULL
    - REVTYPE (TINYINT) NULL
    - FOREIGN KEY (parent_fkey) REFERENCES business_entity(pkey)
    - FOREIGN KEY (last_txn_fkey) REFERENCES transaction(pkey)
    - FOREIGN KEY (customer_fkey) REFERENCES business_entity(pkey)

## Table: loadrequest
  Table: loadrequest
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - Description (VARCHAR(255)) NULL
    - entityid (VARCHAR(255)) NULL
    - is_debit (BIT) NULL
    - loadamount (DOUBLE) NULL

## Table: loan_book
  Table: loan_book
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - emi (VARCHAR(255)) NULL
    - interest_rate (DOUBLE) NULL
    - funding_amount (DOUBLE) NULL
    - funding_entity (VARCHAR(255)) NULL
    - gst (VARCHAR(255)) NULL
    - interestRate (VARCHAR(255)) NULL
    - limit_blocked (DOUBLE) NULL
    - loan_account_no (VARCHAR(255)) NULL
    - loan_amount (VARCHAR(255)) NULL
    - loan_ref_no (VARCHAR(255)) NULL
    - loan_request_id (VARCHAR(255)) NULL
    - loan_rule_id (VARCHAR(255)) NULL
    - loanStatus (INTEGER) NULL
    - processingFee (DOUBLE) NULL
    - origin (INTEGER) NULL
    - type (INTEGER) NULL
    - tenure (VARCHAR(255)) NULL
    - total_gst (VARCHAR(255)) NULL
    - total_interest (VARCHAR(255)) NULL
    - customer_fkey (BIGINT) NULL
    - FOREIGN KEY (customer_fkey) REFERENCES business_entity(pkey)

## Table: loan_book_aud
  Table: loan_book_aud
    - pkey (BIGINT) NOT NULL
    - REV (INTEGER) NOT NULL
    - REVTYPE (TINYINT) NULL
    - emi (DECIMAL(12, 2)) NULL
    - entity_fkey (BIGINT) NULL
    - interest_rate (DECIMAL(12, 2)) NULL
    - last_emi_date (DECIMAL(12, 2)) NULL
    - loan_account_no (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - loan_amount (DECIMAL(12, 2)) NULL
    - no_of_months (INTEGER) NULL
    - FOREIGN KEY (REV) REFERENCES REVINFO(REV)

## Table: loan_detail
  Table: loan_detail
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - cancelledAmount (DOUBLE) NULL
    - loanAmount (DOUBLE) NULL
    - loanId (VARCHAR(255)) NULL
    - principalOutstanding (VARCHAR(255)) NULL
    - loanCreatedDate (DATETIME) NULL
    - customer_fkey (BIGINT) NULL
    - status (VARCHAR(255)) NULL
    - next_installment_date (DATETIME) NULL

## Table: loan_emi
  Table: loan_emi
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - bill_date (DATETIME) NULL
    - closing_principal (DOUBLE) NULL
    - emi_amount (DOUBLE) NULL
    - status (INTEGER) NULL
    - gst (DOUBLE) NULL
    - installment_no (INTEGER) NULL
    - interest (DOUBLE) NULL
    - late_fees (DOUBLE) NULL
    - opening_principal (DOUBLE) NULL
    - other_fees (DOUBLE) NULL
    - other_fees_gst (DOUBLE) NULL
    - principal (DOUBLE) NULL
    - loan_fkey (BIGINT) NULL
    - FOREIGN KEY (loan_fkey) REFERENCES loan_book(pkey)

## Table: loan_pre_closure_reqs
  Table: loan_pre_closure_reqs
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - closureDate (DATETIME) NULL
    - paymentId (VARCHAR(255)) NULL
    - preclosureFees (DOUBLE) NULL
    - preclosureFeesGst (DOUBLE) NULL
    - preclosureGstAmount (DOUBLE) NULL
    - preclosureInterestAmount (DOUBLE) NULL
    - preclosurePrincipalAmount (DOUBLE) NULL
    - requestId (VARCHAR(255)) NULL
    - statementGeneratedAmount (DOUBLE) NULL
    - status (INTEGER) NULL
    - totalPayableAmount (DOUBLE) NULL
    - unpaidGst (DOUBLE) NULL
    - unpaidInterest (DOUBLE) NULL
    - unpaidLateFees (DOUBLE) NULL
    - unpaidLateFeesGst (DOUBLE) NULL
    - unpaidPreEmiGst (DOUBLE) NULL
    - unpaidPreEmiInterest (DOUBLE) NULL
    - unpaidProcessingFees (DOUBLE) NULL
    - unpaidProcessingFeesGst (DOUBLE) NULL
    - unpaidReschedulingFees (DOUBLE) NULL
    - unpaidReschedulingFeesGst (DOUBLE) NULL
    - customer_fkey (BIGINT) NULL
    - loan_fkey (BIGINT) NULL
    - FOREIGN KEY (customer_fkey) REFERENCES business_entity(pkey)
    - FOREIGN KEY (loan_fkey) REFERENCES loan_book(pkey)

## Table: loan_repay_req
  Table: loan_repay_req
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - amount (VARCHAR(255)) NULL
    - latePaymentFee (DOUBLE) NULL
    - loanId (VARCHAR(255)) NULL
    - paymentId (VARCHAR(255)) NULL
    - reason (VARCHAR(255)) NULL
    - status (INTEGER) NULL
    - surplusAmount (DOUBLE) NULL

## Table: loan_reschedule_reqs
  Table: loan_reschedule_reqs
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - request_id (VARCHAR(255)) NULL
    - rescheduleType (INTEGER) NULL
    - rescheduleValue (VARCHAR(255)) NULL
    - statementGeneratedAmount (DOUBLE) NULL
    - status (INTEGER) NULL
    - customer_fkey (BIGINT) NULL
    - loan_fkey (BIGINT) NULL
    - FOREIGN KEY (loan_fkey) REFERENCES loan_book(pkey)
    - FOREIGN KEY (customer_fkey) REFERENCES business_entity(pkey)

## Table: loan_statement_mapping
  Table: loan_statement_mapping
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - currentInstallmentAmount (DOUBLE) NULL
    - currentInstallmentNo (VARCHAR(255)) NULL
    - loanAmount (DOUBLE) NULL
    - principalOutstanding (DOUBLE) NULL
    - principalPaid (DOUBLE) NULL
    - totalNoOfInstallments (VARCHAR(255)) NULL
    - customer_fkey (BIGINT) NULL
    - stmt_pkey (BIGINT) NULL
    - loanId (VARCHAR(255)) NULL
    - charges (DOUBLE) NULL
    - totalAmount (DOUBLE) NULL
    - totalPaid (DOUBLE) NULL
    - interestRate (DOUBLE) NULL
    - noOfRepayments (INTEGER) NULL
    - emiAmount (DOUBLE) NULL
    - currentInstallmentPrincipal (DOUBLE) NULL
    - currentInstallmentInterest (DOUBLE) NULL
    - FOREIGN KEY (customer_fkey) REFERENCES business_entity(pkey)

## Table: loan_transaction
  Table: loan_transaction
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - after_emi_principal (DECIMAL(12, 2)) NULL
    - amount (DECIMAL(12, 2)) NULL
    - before_emi_principal (DECIMAL(12, 2)) NULL
    - fees (DECIMAL(12, 2)) NULL
    - interest (DECIMAL(12, 2)) NULL
    - loan_fkey (BIGINT) NULL
    - no_of_months (INTEGER) NULL
    - type (INTEGER) NULL

## Table: loan_transaction_mapping
  Table: loan_transaction_mapping
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - amountConvertedToLoan (DOUBLE) NULL
    - cancelledAmount (DOUBLE) NULL
    - loanId (VARCHAR(255)) NULL
    - statement_transactions (BIGINT) NULL
    - customer_fkey (BIGINT) NULL
    - FOREIGN KEY (statement_transactions) REFERENCES statement_transactions(pkey)

## Table: loan_txn_mapping
  Table: loan_txn_mapping
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - status (INTEGER) NULL
    - loan_request (BIGINT) NULL
    - statement_transactions (BIGINT) NULL
    - FOREIGN KEY (loan_request) REFERENCES loan_book(pkey)
    - FOREIGN KEY (statement_transactions) REFERENCES statement_transactions(pkey)

## Table: master_authorization_message
  Table: master_authorization_message
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - accountIdentification1 (VARCHAR(255)) NULL
    - accountIdentification2 (VARCHAR(255)) NULL
    - acquiringCountryCode (VARCHAR(255)) NULL
    - acquiringInstitutionCode (VARCHAR(255)) NULL
    - additionalAmount (VARCHAR(255)) NULL
    - additionalResponseData (VARCHAR(255)) NULL
    - adviceReasonCode (VARCHAR(255)) NULL
    - authorizationIdResponse (VARCHAR(255)) NULL
    - cardAcceptorId (VARCHAR(255)) NULL
    - cardAcceptorNameLocation (VARCHAR(255)) NULL
    - cardAcceptorTerminalId (VARCHAR(255)) NULL
    - cardHolderBillingAmount (VARCHAR(255)) NULL
    - cardSeqNumber (VARCHAR(255)) NULL
    - cardholderBillingConversionRate (VARCHAR(255)) NULL
    - cardholderBillingCurrencyCode (VARCHAR(255)) NULL
    - conversionDate (VARCHAR(255)) NULL
    - dateLocalTransaction (VARCHAR(255)) NULL
    - dateTimeTransaction (VARCHAR(255)) NULL
    - expiryDate (VARCHAR(255)) NULL
    - feesAmount (VARCHAR(255)) NULL
    - forwardingInstitutionCode (VARCHAR(255)) NULL
    - mcc (VARCHAR(255)) NULL
    - mti (VARCHAR(255)) NULL
    - networkManagementCode (VARCHAR(255)) NULL
    - pan (VARCHAR(255)) NULL
    - pointOfServiceConditionCode (VARCHAR(255)) NULL
    - posDataCode (VARCHAR(255)) NULL
    - posEntryMode (VARCHAR(255)) NULL
    - processingCode (VARCHAR(255)) NULL
    - replacementAmount (VARCHAR(255)) NULL
    - responseCode (VARCHAR(255)) NULL
    - rrn (VARCHAR(255)) NULL
    - serviceConditionCode (VARCHAR(255)) NULL
    - settlementAmount (VARCHAR(255)) NULL
    - settlementConversionRate (VARCHAR(255)) NULL
    - settlementCurrencyCode (VARCHAR(255)) NULL
    - settlementDate (VARCHAR(255)) NULL
    - stan (VARCHAR(255)) NULL
    - timeLocalTransaction (VARCHAR(255)) NULL
    - transactionAmount (VARCHAR(255)) NULL
    - transactionCurrencyCode (VARCHAR(255)) NULL
    - updated (INTEGER) NULL
    - networkData (VARCHAR(255)) NULL
    - kitNo (VARCHAR(255)) NULL
    - description (VARCHAR(255)) NULL
    - originalDataElement (VARCHAR(50)) NULL
    - encryptedHexCardNo (VARCHAR(100)) NULL
    - panSerialNumber (VARCHAR(20)) NULL
    - isTokenized (TINYINT) NULL
    - ecomAcsTranId (VARCHAR(255)) NULL
    - eciIndicator (VARCHAR(10)) NULL

## Table: master_pass_response
  Table: master_pass_response
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - TransferRequestId (VARCHAR(255)) NULL
    - nw_ref_no (VARCHAR(255)) NULL
    - response_code (VARCHAR(255)) NULL
    - description (VARCHAR(255)) NULL
    - txn_settlement_date (VARCHAR(255)) NULL
    - txn_submit_datetime (VARCHAR(255)) NULL
    - stan (VARCHAR(255)) NULL
    - txn_type (VARCHAR(255)) NULL
    - TransferTransactionReference (VARCHAR(255)) NULL
    - transferTransactionHistoryTransactionNetworkReferenceNumber (VARCHAR(255)) NULL
    - transferTransactionHistoryTransactionResponseCode (VARCHAR(255)) NULL
    - transferTransactionHistoryTransactionResponseDescription (VARCHAR(255)) NULL
    - transferTransactionHistoryTransactionSettlementDate (VARCHAR(255)) NULL
    - transferTransactionHistoryTransactionSubmitDateTime (VARCHAR(255)) NULL
    - transferTransactionHistoryTransactionSystemTraceAuditNumber (VARCHAR(255)) NULL
    - transferTransactionHistoryTransactionType (VARCHAR(255)) NULL
    - reqTranId (VARCHAR(255)) NULL

## Table: mastercard_send_req
  Table: mastercard_send_req
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - amount (VARCHAR(255)) NULL
    - apiType (VARCHAR(255)) NULL
    - channel (VARCHAR(255)) NULL
    - currency (VARCHAR(255)) NULL
    - entity (VARCHAR(255)) NULL
    - fundingSource (VARCHAR(255)) NULL
    - mcc (VARCHAR(255)) NULL
    - participantCardAcceptorId (VARCHAR(255)) NULL
    - participantCustomerServiceContactInfo (VARCHAR(255)) NULL
    - partnerId (VARCHAR(255)) NULL
    - paymentOriginationCountry (VARCHAR(255)) NULL
    - paymentType (VARCHAR(255)) NULL
    - recipientAccountNo (VARCHAR(255)) NULL
    - recipientAccountUri (VARCHAR(255)) NULL
    - recipientAddressCity (VARCHAR(255)) NULL
    - recipientAddressCountry (VARCHAR(255)) NULL
    - recipientAddressCountrySubdivision (VARCHAR(255)) NULL
    - recipientAddressLine1 (VARCHAR(255)) NULL
    - recipientAddressLine2 (VARCHAR(255)) NULL
    - recipientAddressPostalCode (VARCHAR(255)) NULL
    - recipientDob (VARCHAR(255)) NULL
    - recipientEmail (VARCHAR(255)) NULL
    - recipientFirstName (VARCHAR(255)) NULL
    - recipientLastName (VARCHAR(255)) NULL
    - recipientMiddleName (VARCHAR(255)) NULL
    - recipientNameOnAccount (VARCHAR(255)) NULL
    - recipientNationality (VARCHAR(255)) NULL
    - recipientPhone (VARCHAR(255)) NULL
    - sanctionScreeningOverride (VARCHAR(255)) NULL
    - senderAccountUri (VARCHAR(255)) NULL
    - senderAddressCity (VARCHAR(255)) NULL
    - senderAddressCountry (VARCHAR(255)) NULL
    - senderAddressCountrySubdivision (VARCHAR(255)) NULL
    - senderAddressLine1 (VARCHAR(255)) NULL
    - senderAddressLine2 (VARCHAR(255)) NULL
    - senderAddressPostalCode (VARCHAR(255)) NULL
    - senderDob (VARCHAR(255)) NULL
    - senderEmail (VARCHAR(255)) NULL
    - senderFirstName (VARCHAR(255)) NULL
    - senderLastName (VARCHAR(255)) NULL
    - senderMiddleName (VARCHAR(255)) NULL
    - senderNationality (VARCHAR(255)) NULL
    - senderPhone (VARCHAR(255)) NULL
    - transferReference (VARCHAR(255)) NULL
    - isTokenized (TINYINT) NULL
    - eligible (TINYINT) NULL
    - issuerName (VARCHAR(255)) NULL
    - cardType (VARCHAR(255)) NULL
    - issuerCountryCode (VARCHAR(255)) NULL
    - fundsAvailability (VARCHAR(255)) NULL
    - currencyCode (VARCHAR(255)) NULL

## Table: mastercard_send_res
  Table: mastercard_send_res
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - amount (VARCHAR(255)) NULL
    - currency (VARCHAR(255)) NULL
    - externalReferenceNo (VARCHAR(255)) NULL
    - network (VARCHAR(255)) NULL
    - networkStatusCode (VARCHAR(255)) NULL
    - networkStatusDescription (VARCHAR(255)) NULL
    - originalStatus (VARCHAR(255)) NULL
    - recipientAccount (VARCHAR(255)) NULL
    - resourceType (VARCHAR(255)) NULL
    - responseCode (VARCHAR(255)) NULL
    - rrn (VARCHAR(255)) NULL
    - stan (VARCHAR(255)) NULL
    - statementDescriptor (VARCHAR(255)) NULL
    - statusReason (VARCHAR(255)) NULL
    - transactionLocalDateTime (VARCHAR(255)) NULL
    - txnId (VARCHAR(255)) NULL
    - txnStatus (VARCHAR(255)) NULL
    - txnType (VARCHAR(255)) NULL
    - uniqueReferenceNumber (VARCHAR(255)) NULL
    - mastercard_send_req_fkey (BIGINT) NULL
    - txnTDateTime (DATETIME) NULL
    - correlationId (VARCHAR(255)) NULL
    - httpStatusCode (INTEGER) NULL
    - FOREIGN KEY (mastercard_send_req_fkey) REFERENCES mastercard_send_req(pkey)

## Table: mcc_product_mapping
  Table: mcc_product_mapping
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - allowed_mcc (VARCHAR(255)) NULL
    - product_fkey (BIGINT) NULL
    - dis_allowed_mcc (VARCHAR(255)) NULL
    - acquirer_ids (TEXT) NULL
    - merchant_ids (TEXT) NULL
    - terminal_ids (TEXT) NULL
    - corporate_fkey (BIGINT) NULL
    - FOREIGN KEY (corporate_fkey) REFERENCES business_entity(pkey)
    - FOREIGN KEY (product_fkey) REFERENCES product(pkey)

## Table: mcc_to_fee
  Table: mcc_to_fee
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - fee_pkey (BIGINT) NULL
    - mcc_pkey (BIGINT) NULL
    - FOREIGN KEY (fee_pkey) REFERENCES fee(pkey)
    - FOREIGN KEY (mcc_pkey) REFERENCES merchant_category_code(pkey)

## Table: membership_fee_tracker
  Table: membership_fee_tracker
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - description (VARCHAR(255)) NULL
    - fee (DOUBLE) NULL
    - isWavedOff (BIT) NULL
    - customer_fkey (BIGINT) NULL
    - nextApplicableDate (DATETIME) NULL
    - FOREIGN KEY (customer_fkey) REFERENCES business_entity(pkey)

## Table: merchant_category
  Table: merchant_category
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - mccCode (VARCHAR(10)) NULL
    - merchantCategory (VARCHAR(255)) NULL
    - merchantTypes (VARCHAR(255)) NULL

## Table: merchant_category_code
  Table: merchant_category_code
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - description (VARCHAR(255)) NULL
    - master_mcc (VARCHAR(255)) NULL
    - merchant_category (INTEGER) NULL
    - visa_mcc (VARCHAR(255)) NULL
    - m2p_code (VARCHAR(255)) NULL
    - merchant_group (VARCHAR(100)) NULL

## Table: merchant_tag
  Table: merchant_tag
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - description (VARCHAR(255)) NULL
    - tagName (VARCHAR(255)) NULL

## Table: merchant_tag_mapping
  Table: merchant_tag_mapping
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - business_entity_fkey (BIGINT) NULL
    - merchant_tag_fkey (BIGINT) NULL

## Table: moratorium
  Table: moratorium
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - customer_fkey (BIGINT) NULL
    - start_date (DATETIME) NULL
    - end_date (DATETIME) NULL
    - min_days (INTEGER) NULL
    - max_days (INTEGER) NULL
    - reference_id (VARCHAR(255)) NOT NULL
    - status (VARCHAR(255)) NOT NULL
    - creation_reason (VARCHAR(255)) NOT NULL
    - termination_reason (VARCHAR(255)) NULL
    - FOREIGN KEY (customer_fkey) REFERENCES business_entity(pkey)

## Table: mp_qr_request
  Table: mp_qr_request
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - additionalMessage (VARCHAR(255)) NULL
    - amount (VARCHAR(255)) NULL
    - cardAcceptorId (VARCHAR(255)) NULL
    - cardAcceptorName (VARCHAR(255)) NULL
    - channel (VARCHAR(255)) NULL
    - currency (VARCHAR(255)) NULL
    - deviceId (VARCHAR(255)) NULL
    - fundingSource (VARCHAR(255)) NULL
    - location (VARCHAR(255)) NULL
    - mastercardAssignedId (VARCHAR(255)) NULL
    - network (VARCHAR(255)) NULL
    - participationId (VARCHAR(255)) NULL
    - partnerId (VARCHAR(255)) NULL
    - paymentOriginationCountry (VARCHAR(255)) NULL
    - paymentType (VARCHAR(255)) NULL
    - recipientAccountUri (VARCHAR(255)) NULL
    - recipientCity (VARCHAR(255)) NULL
    - recipientCountry (VARCHAR(255)) NULL
    - recipientCountrySubdivision (VARCHAR(255)) NULL
    - recipientEmail (VARCHAR(255)) NULL
    - recipientFirstName (VARCHAR(255)) NULL
    - recipientLastName (VARCHAR(255)) NULL
    - recipientLine1 (VARCHAR(255)) NULL
    - recipientLine2 (VARCHAR(255)) NULL
    - recipientMcc (VARCHAR(255)) NULL
    - recipientMiddleName (VARCHAR(255)) NULL
    - recipientPhone (VARCHAR(255)) NULL
    - recipientPostalCode (VARCHAR(255)) NULL
    - referenceNumber (VARCHAR(255)) NULL
    - senderAccountUri (VARCHAR(255)) NULL
    - senderCity (VARCHAR(255)) NULL
    - senderCountry (VARCHAR(255)) NULL
    - senderCountrySubdivision (VARCHAR(255)) NULL
    - senderDateOfBirth (VARCHAR(255)) NULL
    - senderEmail (VARCHAR(255)) NULL
    - senderFirstName (VARCHAR(255)) NULL
    - senderLastName (VARCHAR(255)) NULL
    - senderLine1 (VARCHAR(255)) NULL
    - senderLine2 (VARCHAR(255)) NULL
    - senderMiddleName (VARCHAR(255)) NULL
    - senderPhone (VARCHAR(255)) NULL
    - senderPostalCode (VARCHAR(255)) NULL
    - transactionLocalDateTime (VARCHAR(255)) NULL
    - transferReference (VARCHAR(255)) NULL
    - kitNo (VARCHAR(255)) NULL

## Table: mp_qr_response
  Table: mp_qr_response
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - currency (VARCHAR(255)) NULL
    - network (VARCHAR(255)) NULL
    - networkStatusCode (VARCHAR(255)) NULL
    - networkStatusDescription (VARCHAR(255)) NULL
    - originalStatus (VARCHAR(255)) NULL
    - recipientAccount (VARCHAR(255)) NULL
    - retrievalReference (VARCHAR(255)) NULL
    - senderAccount (VARCHAR(255)) NULL
    - stan (VARCHAR(255)) NULL
    - status (VARCHAR(255)) NULL
    - statusReason (VARCHAR(255)) NULL
    - transactionLocalDateTime (VARCHAR(255)) NULL
    - transferReference (VARCHAR(255)) NULL
    - type (VARCHAR(255)) NULL
    - uniqueReferenceNumber (VARCHAR(255)) NULL
    - value (VARCHAR(255)) NULL

## Table: mvisa_receive_advice_req
  Table: mvisa_receive_advice_req
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - authIdResponse (VARCHAR(255)) NULL
    - messageType (VARCHAR(255)) NULL
    - rejectionCode (VARCHAR(255)) NULL
    - responseCode (VARCHAR(255)) NULL
    - billId (VARCHAR(255)) NULL
    - billIdFormat (VARCHAR(255)) NULL
    - consumerName (VARCHAR(255)) NULL
    - consumerPAN (VARCHAR(255)) NULL
    - decimalPositionIndicator (INTEGER) NULL
    - encConsumerName (VARCHAR(255)) NOT NULL
    - encConsumerPAN (VARCHAR(255)) NOT NULL
    - encMerchantPAN (VARCHAR(255)) NOT NULL
    - localTransactionDate (VARCHAR(255)) NOT NULL
    - localTransactionTime (VARCHAR(255)) NOT NULL
    - merchantPAN (VARCHAR(255)) NULL
    - originatorBIN (DECIMAL(19, 2)) NOT NULL
    - originatorCountryCode (VARCHAR(255)) NOT NULL
    - refId (VARCHAR(255)) NULL
    - retrievalReferenceNumber (DECIMAL(19, 2)) NOT NULL
    - systemTraceAuditNumber (VARCHAR(255)) NOT NULL
    - transactionAmount (DECIMAL(19, 2)) NULL
    - transactionCurrencyCode (VARCHAR(255)) NOT NULL
    - transactionFeeAmount (DECIMAL(19, 2)) NULL
    - transmissionDateTime (VARCHAR(255)) NOT NULL
    - velocityLimitIndicator (INTEGER) NULL
    - visaTransactionId (VARCHAR(255)) NOT NULL

## Table: mvisa_receive_mp_req_res
  Table: mvisa_receive_mp_req_res
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - decimalPositionIndicator (INTEGER) NULL
    - localTransactionDate (VARCHAR(255)) NOT NULL
    - localTransactionTime (VARCHAR(255)) NOT NULL
    - originatorBIN (DECIMAL(19, 2)) NOT NULL
    - originatorCountryCode (VARCHAR(255)) NOT NULL
    - retrievalReferenceNumber (DECIMAL(19, 2)) NOT NULL
    - systemTraceAuditNumber (VARCHAR(255)) NOT NULL
    - transactionAmount (DECIMAL(19, 2)) NOT NULL
    - transactionCurrencyCode (VARCHAR(255)) NOT NULL
    - transmissionDateTime (VARCHAR(255)) NOT NULL
    - velocityLimitIndicator (INTEGER) NULL
    - visaTransactionId (VARCHAR(255)) NOT NULL
    - authIdResponse (VARCHAR(255)) NULL
    - billId (VARCHAR(255)) NULL
    - billIdFormat (VARCHAR(255)) NULL
    - consumerName (VARCHAR(255)) NULL
    - consumerPAN (VARCHAR(255)) NULL
    - encConsumerName (VARCHAR(2550)) NOT NULL
    - encConsumerPAN (VARCHAR(2550)) NOT NULL
    - encMerchantPAN (VARCHAR(2550)) NOT NULL
    - merchantPAN (VARCHAR(255)) NULL
    - receiverTransactionId (VARCHAR(255)) NULL
    - refId (VARCHAR(255)) NULL
    - responseCode (VARCHAR(255)) NULL
    - transactionFeeAmount (DECIMAL(19, 2)) NULL
    - mcc (VARCHAR(255)) NULL

## Table: mvisa_transaction_req
  Table: mvisa_transaction_req
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - acquirerCountryCode (VARCHAR(255)) NULL
    - acquiringBin (VARCHAR(255)) NULL
    - retrievalReferenceNumber (VARCHAR(255)) NULL
    - systemsTraceAuditNumber (VARCHAR(255)) NULL
    - amount (VARCHAR(255)) NULL
    - businessApplicationId (VARCHAR(255)) NULL
    - feeProgramIndicator (VARCHAR(255)) NULL
    - localTransactionDateTime (VARCHAR(255)) NULL
    - merchantCategoryCode (VARCHAR(255)) NULL
    - recipientName (VARCHAR(255)) NULL
    - recipientPrimaryAccountNumber (VARCHAR(255)) NULL
    - referenceNumber (VARCHAR(255)) NULL
    - secondaryId (VARCHAR(255)) NULL
    - senderAccountNumber (VARCHAR(255)) NULL
    - senderAddress (VARCHAR(255)) NULL
    - senderCity (VARCHAR(255)) NULL
    - senderCountryCode (VARCHAR(255)) NULL
    - senderName (VARCHAR(255)) NULL
    - senderReference (VARCHAR(255)) NULL
    - senderStateCode (VARCHAR(255)) NULL
    - sourceOfFundsCode (VARCHAR(255)) NULL
    - transactionCurrencyCode (VARCHAR(255)) NULL
    - transactionFeeAmt (VARCHAR(255)) NULL
    - transactionIdentifier (VARCHAR(255)) NULL
    - card_acceptor_fkey (BIGINT) NULL
    - point_of_service_fkey (BIGINT) NULL
    - purchase_identifier_fkey (BIGINT) NULL
    - kitNo (VARCHAR(255)) NULL
    - purposeOfPayment (VARCHAR(255)) NULL
    - issuerName (VARCHAR(255)) NULL
    - cardType (VARCHAR(255)) NULL
    - senderPostalCode (VARCHAR(255)) NULL
    - pushFundsAllowed (VARCHAR(255)) NULL
    - fastFundsAllowed (VARCHAR(255)) NULL
    - issuerCountryCode (VARCHAR(255)) NULL
    - currencyCode (VARCHAR(255)) NULL
    - FOREIGN KEY (card_acceptor_fkey) REFERENCES card_acceptor(pkey)
    - FOREIGN KEY (purchase_identifier_fkey) REFERENCES push_txn_id(pkey)
    - FOREIGN KEY (point_of_service_fkey) REFERENCES point_of_service(pkey)

## Table: mvisa_transaction_response
  Table: mvisa_transaction_response
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - action_code (VARCHAR(255)) NULL
    - approval_code (VARCHAR(255)) NULL
    - errorMessage (VARCHAR(255)) NULL
    - feeProgramIndicator (VARCHAR(255)) NULL
    - merchantCategoryCode (VARCHAR(255)) NULL
    - response_code (VARCHAR(255)) NULL
    - retrievalReferenceNumber (VARCHAR(255)) NULL
    - transaction_identifier (VARCHAR(255)) NULL
    - transmission_date_time (VARCHAR(255)) NULL
    - card_acceptor_fkey (BIGINT) NULL
    - mvisa_transaction_req_fkey (BIGINT) NULL
    - purchase_identifier_fkey (BIGINT) NULL
    - reqTranId (VARCHAR(255)) NULL
    - correlationId (VARCHAR(255)) NULL
    - httpStatusCode (INTEGER) NULL
    - transactionQueryStatus (VARCHAR(100)) NULL
    - FOREIGN KEY (mvisa_transaction_req_fkey) REFERENCES mvisa_transaction_req(pkey)
    - FOREIGN KEY (card_acceptor_fkey) REFERENCES card_acceptor(pkey)
    - FOREIGN KEY (purchase_identifier_fkey) REFERENCES push_txn_id(pkey)

## Table: ncmc_autopay_mandate
  Table: ncmc_autopay_mandate
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - payerVPA (VARCHAR(255)) NULL
    - entity_id (VARCHAR(255)) NULL
    - threshold_amount (VARCHAR(255)) NULL
    - topup_amount (VARCHAR(255)) NULL
    - expiry (DATETIME) NULL
    - last_executed_date (DATETIME) NULL
    - status_mandate (VARCHAR(255)) NULL
    - UMN (VARCHAR(255)) NULL
    - business_entity_fkey (BIGINT) NULL
    - FOREIGN KEY (business_entity_fkey) REFERENCES business_entity(pkey)

## Table: ncmc_autopay_request_audit
  Table: ncmc_autopay_request_audit
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - txn_id (VARCHAR(255)) NULL
    - mandate_event (VARCHAR(255)) NULL
    - entity_id (VARCHAR(255)) NULL
    - status_autopay (VARCHAR(255)) NULL
    - update_fields (VARCHAR(255)) NULL

## Table: neo_customer_data
  Table: neo_customer_data
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - cifNumber (TEXT) NULL
    - corporate (VARCHAR(255)) NULL
    - entityId (VARCHAR(255)) NULL
    - application_id (VARCHAR(255)) NULL
    - personal_id (TEXT) NULL
    - national_id (TEXT) NULL
    - staff_flag (BIT) NULL
    - staff_id (VARCHAR(255)) NULL
    - nationality (VARCHAR(255)) NULL
    - nationality_doi (VARCHAR(255)) NULL
    - nationality_poi (VARCHAR(255)) NULL
    - contract_number (VARCHAR(255)) NULL
    - hashCifNumber (VARCHAR(512)) NULL
    - hashPersonalId (VARCHAR(512)) NULL
    - hashNationalId (VARCHAR(512)) NULL

## Table: neo_transaction
  Table: neo_transaction
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - accountNo (VARCHAR(255)) NULL
    - acquirerCountryCode (VARCHAR(255)) NULL
    - amount (DOUBLE) NULL
    - authCode (VARCHAR(255)) NULL
    - balance (DOUBLE) NULL
    - bankTxnId (VARCHAR(255)) NULL
    - billRefNo (VARCHAR(255)) NULL
    - combinedTxnRef (BIGINT) NULL
    - convertedAmount (DOUBLE) NULL
    - description (VARCHAR(255)) NULL
    - externalTransactionId (VARCHAR(255)) NULL
    - kitNo (VARCHAR(255)) NULL
    - limitCurrencyCode (VARCHAR(255)) NULL
    - mcc (VARCHAR(255)) NULL
    - networkType (INTEGER) NULL
    - otherPartyBusiness (VARCHAR(255)) NULL
    - otherPartyId (VARCHAR(255)) NULL
    - otherPartyName (VARCHAR(255)) NULL
    - rrn (VARCHAR(255)) NULL
    - stan (VARCHAR(255)) NULL
    - transactionCurrencyCode (VARCHAR(255)) NULL
    - transactionFees (VARCHAR(255)) NULL
    - transactionStatus (INTEGER) NULL
    - txRef (BIGINT) NULL
    - txnOrigin (INTEGER) NULL
    - txnType (INTEGER) NULL
    - transactionDate (DATETIME) NULL

## Table: netc_authorization_message
  Table: netc_authorization_message
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - amount (VARCHAR(255)) NULL
    - merchantId (VARCHAR(255)) NULL
    - msgId (VARCHAR(255)) NULL
    - orgId (VARCHAR(255)) NULL
    - response (VARCHAR(255)) NULL
    - ts (VARCHAR(255)) NULL
    - txId (VARCHAR(255)) NULL
    - txnId (VARCHAR(255)) NULL
    - type (VARCHAR(255)) NULL
    - vehicleTagId (VARCHAR(255)) NULL
    - vehicleTid (VARCHAR(255)) NULL
    - merchantGeoCode (VARCHAR(255)) NULL
    - merchantName (VARCHAR(255)) NULL
    - merchantType (VARCHAR(255)) NULL
    - refId (VARCHAR(255)) NULL
    - kitNo (INTEGER) NULL

## Table: netc_tag_req_res
  Table: netc_tag_req_res
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - excCode (VARCHAR(255)) NULL
    - retryAttempts (INTEGER) NULL
    - status (VARCHAR(255)) NULL
    - tagId (VARCHAR(255)) NULL

## Table: network_restricted_fields
  Table: network_restricted_fields
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - network (INTEGER) NULL
    - restricted_field (VARCHAR(255)) NULL
    - restricted_field_name (VARCHAR(255)) NULL

## Table: nominee_info
  Table: nominee_info
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - accountNo (VARCHAR(255)) NULL
    - corporate (VARCHAR(255)) NULL
    - entityId (VARCHAR(255)) NULL
    - guardianName (VARCHAR(255)) NULL
    - isMinor (BIT) NULL
    - nomineeDOB (DATETIME) NULL
    - nomineeName (VARCHAR(255)) NULL
    - nomineeRelationship (VARCHAR(255)) NULL

## Table: notification
  Table: notification
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - entity_id (VARCHAR(255)) NULL
    - notified (INTEGER) NULL
    - notified_date (DATE) NULL
    - notification_category (INTEGER) NULL
    - remainder_sent_days (BIGINT) NULL

## Table: notify_auth_status
  Table: notify_auth_status
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - status (INTEGER) NULL
    - txnRefNo (VARCHAR(255)) NULL
    - customer_fkey (BIGINT) NULL
    - FOREIGN KEY (customer_fkey) REFERENCES business_entity(pkey)

## Table: npa_customer_mapping
  Table: npa_customer_mapping
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - npa_flag (INTEGER) NULL
    - npa_date (DATETIME) NULL
    - npa_source (INTEGER) NULL
    - customer_fkey (BIGINT) NULL
    - source_account_number (VARCHAR(255)) NULL
    - ext_asset_type (VARCHAR(255)) NULL
    - provision_amount (DOUBLE) NULL
    - last_modified_date (DATETIME) NULL
    - reason (VARCHAR(255)) NULL
    - last_statement_txn_pkey_to_run_accounting (BIGINT) NULL
    - npa_date_with_inclusive_due_date (DATETIME) NULL

## Table: otp
  Table: otp
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - attempts (INTEGER) NULL
    - entityId (VARCHAR(255)) NULL
    - mobileNo (VARCHAR(255)) NULL
    - otp (INTEGER) NULL
    - timeStamp (DATETIME) NULL
    - valid (INTEGER) NULL
    - encryptedotp (VARCHAR(255)) NULL
    - otpType (VARCHAR(255)) NULL
    - resent (INTEGER) NULL

## Table: otp_attempts
  Table: otp_attempts
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - attempts (INTEGER) NULL
    - entityId (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - mobileNo (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - generatedAttempts (INTEGER) NULL

## Table: outstanding_details
  Table: outstanding_details
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(64) COLLATE "utf8mb4_unicode_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(64) COLLATE "utf8mb4_unicode_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - entity_id (VARCHAR(255) COLLATE "utf8mb4_0900_ai_ci") NULL
    - outstanding_type (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - total_outstanding (DOUBLE) NULL
    - total_principal (DOUBLE) NULL
    - write_off_date (DATE) NULL
    - last_stmt_txn_pkey_for_accounting (BIGINT) NULL

## Table: outstanding_details_trail
  Table: outstanding_details_trail
    - pkey (BIGINT) NOT NULL
    - REV (INTEGER) NOT NULL
    - REVTYPE (TINYINT) NULL
    - entity_id (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - outstanding_type (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - total_outstanding (DOUBLE) NULL
    - total_principal (DOUBLE) NULL
    - write_off_date (DATE) NULL
    - last_stmt_txn_pkey_for_accounting (BIGINT) NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - FOREIGN KEY (REV) REFERENCES REVINFO(REV)

## Table: password_kit_mapping
  Table: password_kit_mapping
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - password (VARCHAR(255)) NULL
    - kitfkey (BIGINT) NULL
    - expDate (DATETIME) NULL
    - attempts (INTEGER) NULL
    - FOREIGN KEY (kitfkey) REFERENCES kit(pkey)

## Table: payment_manager_reqest
  Table: payment_manager_reqest
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - action (VARCHAR(255)) NULL
    - amount (DOUBLE) NULL
    - authCode (VARCHAR(255)) NULL
    - billRefNo (VARCHAR(255)) NULL
    - businessEntityId (VARCHAR(255)) NULL
    - businessType (VARCHAR(255)) NULL
    - contactNo (VARCHAR(255)) NULL
    - description (VARCHAR(255)) NULL
    - exception (VARCHAR(255)) NULL
    - externalTransactionId (VARCHAR(255)) NULL
    - firstName (VARCHAR(255)) NULL
    - fromEntityId (VARCHAR(255)) NULL
    - merchantData (VARCHAR(255)) NULL
    - productId (VARCHAR(255)) NULL
    - retrivalReferenceNo (VARCHAR(255)) NULL
    - senderCardNo (VARCHAR(255)) NULL
    - tipAmount (DOUBLE) NULL
    - toEntityId (VARCHAR(255)) NULL
    - transactionOrigin (VARCHAR(255)) NULL
    - transactionType (VARCHAR(255)) NULL
    - txId (BIGINT) NULL
    - txnStatus (INTEGER) NULL
    - networkType (INTEGER) NULL
    - yapcode (INTEGER) NULL
    - networkStatusFetchCounter (INTEGER) NULL
    - senderName (VARCHAR(255)) NULL
    - senderPostalCode (VARCHAR(255)) NULL
    - senderStreet (VARCHAR(255)) NULL
    - senderAddress (VARCHAR(255)) NULL
    - senderPhone (VARCHAR(255)) NULL
    - senderEmail (VARCHAR(255)) NULL
    - senderCity (VARCHAR(255)) NULL
    - senderStateCode (VARCHAR(255)) NULL
    - senderCountryCode (VARCHAR(255)) NULL
    - originalTransactionMcc (VARCHAR(255)) NULL
    - originalTransactionNumber (VARCHAR(255)) NULL
    - originalTransactionMerchantName (VARCHAR(255)) NULL

## Table: physical_statement_request
  Table: physical_statement_request
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - status (INTEGER) NULL
    - customer_fkey (BIGINT) NULL
    - stmt_customer (BIGINT) NULL
    - FOREIGN KEY (stmt_customer) REFERENCES statement_customer_mapping(pkey)
    - FOREIGN KEY (customer_fkey) REFERENCES business_entity(pkey)

## Table: pin_attempt_entry
  Table: pin_attempt_entry
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - noofAttempt (INTEGER) NULL
    - kit_fkey (BIGINT) NULL
    - count (INTEGER) NULL
    - be_fkey (BIGINT) NULL
    - FOREIGN KEY (kit_fkey) REFERENCES kit(pkey)

## Table: point_of_service
  Table: point_of_service
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - moto_eci_indicator (VARCHAR(255)) NULL
    - pan_entry_mode (VARCHAR(255)) NULL
    - pos_condition_code (VARCHAR(255)) NULL

## Table: pre_close_loan_details
  Table: pre_close_loan_details
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(64) COLLATE "utf8mb4_unicode_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(64) COLLATE "utf8mb4_unicode_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - entity_id (VARCHAR(255) COLLATE "utf8mb4_0900_ai_ci") NULL
    - loan_id (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - pre_close_details (LONGTEXT) NULL

## Table: preferences
  Table: preferences
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - atm (INTEGER) NULL
    - contact1 (VARCHAR(255)) NULL
    - contact2 (VARCHAR(255)) NULL
    - allowed_countries (VARCHAR(255)) NULL
    - ecom (INTEGER) NULL
    - email1 (VARCHAR(255)) NULL
    - email2 (VARCHAR(255)) NULL
    - international (INTEGER) NULL
    - allowed_limit (DOUBLE) NULL
    - pos (INTEGER) NULL
    - customer_fkey (BIGINT) NULL
    - dcc (INTEGER) NULL
    - contactless (INTEGER) NULL
    - alias_name (VARCHAR(255)) NULL
    - fourth_line (VARCHAR(255)) NULL
    - allowed_rule_fkey (BIGINT) NULL
    - disallowed_rule_fkey (BIGINT) NULL
    - limit_currency (VARCHAR(50)) NULL
    - secondary_kit_no (VARCHAR(50)) NULL
    - allowed_cash_limit (DOUBLE) NULL
    - locked (BIT) NULL
    - kit_fkey (BIGINT) NULL
    - cardArtNo (VARCHAR(255)) NULL
    - preferred_language (VARCHAR(10)) NULL
    - upi (INTEGER) NULL
    - FOREIGN KEY (customer_fkey) REFERENCES business_entity(pkey)
    - FOREIGN KEY (kit_fkey) REFERENCES kit(pkey)

## Table: product
  Table: product
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - product_name (VARCHAR(255)) NULL
    - product_id (VARCHAR(255)) NULL
    - yse_id (VARCHAR(255)) NULL
    - corporate_fkey (BIGINT) NULL
    - crncy_cde (VARCHAR(255)) NULL
    - FOREIGN KEY (corporate_fkey) REFERENCES business_entity(pkey)

## Table: push_transaction_request
  Table: push_transaction_request
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - acquirerCountryCode (VARCHAR(255)) NULL
    - acquiringBin (VARCHAR(255)) NULL
    - retrievalReferenceNumber (VARCHAR(255)) NULL
    - systemsTraceAuditNumber (VARCHAR(255)) NULL
    - amount (VARCHAR(255)) NULL
    - businessApplicationId (VARCHAR(255)) NULL
    - localTransactionDateTime (VARCHAR(255)) NULL
    - merchantCategoryCode (VARCHAR(255)) NULL
    - recipientName (VARCHAR(255)) NULL
    - recipientPrimaryAccountNumber (VARCHAR(255)) NULL
    - senderAccountNumber (VARCHAR(255)) NULL
    - senderAddress (VARCHAR(255)) NULL
    - senderCity (VARCHAR(255)) NULL
    - senderCountryCode (VARCHAR(255)) NULL
    - senderName (VARCHAR(255)) NULL
    - senderReference (VARCHAR(255)) NULL
    - senderStateCode (VARCHAR(255)) NULL
    - sourceOfFundsCode (VARCHAR(255)) NULL
    - transactionCurrencyCode (VARCHAR(255)) NULL
    - transactionFeeAmt (VARCHAR(255)) NULL
    - transactionIdentifier (VARCHAR(255)) NULL
    - card_acceptor_fkey (BIGINT) NULL
    - kitNo (VARCHAR(255)) NULL
    - FOREIGN KEY (card_acceptor_fkey) REFERENCES card_acceptor(pkey)

## Table: push_transaction_response
  Table: push_transaction_response
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - action_code (VARCHAR(255)) NULL
    - approval_code (VARCHAR(255)) NULL
    - errorMessage (VARCHAR(255)) NULL
    - response_code (VARCHAR(255)) NULL
    - transaction_identifier (VARCHAR(255)) NULL
    - transmission_date_time (VARCHAR(255)) NULL
    - push_transaction_request_fkey (BIGINT) NULL
    - reqTranId (VARCHAR(255)) NULL
    - FOREIGN KEY (push_transaction_request_fkey) REFERENCES push_transaction_request(pkey)

## Table: push_txn_id
  Table: push_txn_id
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - reference_number (VARCHAR(255)) NULL
    - type (VARCHAR(255)) NULL

## Table: recent_transaction
  Table: recent_transaction
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - amount (VARCHAR(255)) NULL
    - authorization1 (VARCHAR(255)) NULL
    - authorization2 (VARCHAR(255)) NULL
    - authorization3 (VARCHAR(255)) NULL
    - fromEntityId (VARCHAR(255)) NULL
    - operatorCode (VARCHAR(255)) NULL
    - qrCode (VARCHAR(255)) NULL
    - serviceProvider (VARCHAR(255)) NULL
    - tip (VARCHAR(255)) NULL
    - toContactNo (VARCHAR(255)) NULL
    - txnType (INTEGER) NULL
    - utilityType (VARCHAR(255)) NULL

## Table: registration_attempted
  Table: registration_attempted
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - id_number (VARCHAR(255)) NULL
    - id_type (VARCHAR(255)) NULL
    - business_entity_fkey (BIGINT) NULL
    - monthly_attempt (INTEGER) NULL
    - yearly_attempt (INTEGER) NULL
    - overall_attempt (INTEGER) NULL
    - daily_attempt (INTEGER) NULL
    - FOREIGN KEY (business_entity_fkey) REFERENCES business_entity(pkey)

## Table: repayment_reversal_trial
  Table: repayment_reversal_trial
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - action_type (VARCHAR(255)) NULL
    - customer_fkey (BIGINT) NULL
    - statement_transaction_fKey (BIGINT) NULL
    - payload (TEXT) NULL
    - FOREIGN KEY (customer_fkey) REFERENCES business_entity(pkey)
    - FOREIGN KEY (statement_transaction_fKey) REFERENCES statement_transactions(pkey)

## Table: replaced_tag_trail
  Table: replaced_tag_trail
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (TINYINT) NULL
    - version (BIGINT) NULL
    - customerId (VARCHAR(255)) NULL
    - vehicleId (VARCHAR(255)) NOT NULL
    - from_agent (VARCHAR(100)) NOT NULL
    - from_sub_agent (VARCHAR(100)) NULL
    - new_kit_no (VARCHAR(100)) NOT NULL
    - card_type (VARCHAR(100)) NOT NULL
    - profile_id (VARCHAR(50)) NOT NULL
    - to_agent (VARCHAR(100)) NOT NULL
    - to_sub_agent (VARCHAR(100)) NULL
    - replaced_kit_no (VARCHAR(255)) NOT NULL

## Table: revolver_category
  Table: revolver_category
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - balance_transfer_allowed (BIT) NULL
    - cash_knockoff_allowed (BIT) NULL
    - disallowed_rule_configuration (TINYBLOB) NULL
    - disallowed_txn_types (VARCHAR(255)) NULL
    - emi_allowed (BIT) NULL
    - enable_revolving_bucket (BIT) NULL
    - loan_on_card_allowed (BIT) NULL
    - longuespace_allowed (BIT) NULL
    - offers_allowed (BIT) NULL
    - revolver_category (VARCHAR(255)) NULL
    - revolver_level (INTEGER) NULL
    - reward_points_allowed (BIT) NULL
    - immediate_due_date (BIT) NULL
    - entire_outstanding_loan_allowed (BIT) NULL

## Table: revolver_customer_mapping
  Table: revolver_customer_mapping
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - customer_fkey (BIGINT) NULL
    - dpd (BIGINT) NULL
    - dpd_updated_date (DATETIME) NULL
    - revolver (BIGINT) NULL
    - first_dpd_date (DATETIME) NULL
    - asset_type (VARCHAR(255)) NULL
    - external_asset_type (VARCHAR(50)) NULL
    - provision_amount (DOUBLE) NULL
    - last_modified_date (DATETIME) NULL
    - worst_external_asset_type (VARCHAR(255)) NULL
    - is_internal_asset_higher (BIT) NULL
    - FOREIGN KEY (revolver) REFERENCES revolver_category(pkey)

## Table: rule
  Table: rule
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - description (VARCHAR(255)) NULL
    - entity_type (INTEGER) NULL
    - name (VARCHAR(255)) NULL
    - rule (VARCHAR(255)) NULL
    - action (INTEGER) NULL
    - channel_pkey (BIGINT) NULL
    - FOREIGN KEY (channel_pkey) REFERENCES channel(pkey)

## Table: rule_bucket_mapping
  Table: rule_bucket_mapping
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - rule_bucket_mapping_name (VARCHAR(255)) NULL
    - bucket (BIGINT) NULL
    - entity_customer (BIGINT) NULL
    - rule (BIGINT) NULL
    - entity_fkey (BIGINT) NULL
    - FOREIGN KEY (rule) REFERENCES credit_rule_configuration(pkey)
    - FOREIGN KEY (entity_fkey) REFERENCES business_entity(pkey)
    - FOREIGN KEY (bucket) REFERENCES buckets(pkey)
    - FOREIGN KEY (entity_customer) REFERENCES business_entity(pkey)

## Table: rule_business_mapping
  Table: rule_business_mapping
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - dcc (BIT) NULL
    - ecom_wo_acs (BIT) NULL
    - ecom_wo_cvv2 (BIT) NULL
    - fallback (BIT) NULL
    - mag_stripe_terminal (BIT) NULL
    - moto (BIT) NULL
    - pre_auth (BIT) NULL
    - transit (BIT) NULL
    - rule_fkey (BIGINT) NULL
    - mag_stripe_nopin (TINYINT) NULL
    - emv_nopin (TINYINT) NULL
    - si (TINYINT) NULL
    - vsc (BIT) NULL
    - mag_stripe_withpin (TINYINT) NULL
    - FOREIGN KEY (rule_fkey) REFERENCES rule_configuration(pkey)

## Table: rule_configuration
  Table: rule_configuration
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - acquirerGrouping (VARCHAR(255)) NULL
    - countryGrouping (VARCHAR(255)) NULL
    - mccGrouping (VARCHAR(255)) NULL
    - merchantGrouping (VARCHAR(255)) NULL
    - perTxnLimit (VARCHAR(255)) NULL
    - terminalGrouping (VARCHAR(255)) NULL
    - txnGrouping (VARCHAR(255)) NULL
    - txnOrigin (VARCHAR(255)) NULL

## Table: rule_group
  Table: rule_group
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - rule_group_description (VARCHAR(255)) NULL
    - rule_group_name (VARCHAR(255)) NULL

## Table: rule_grouping
  Table: rule_grouping
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - rule_group (BIGINT) NULL
    - rule_values (BIGINT) NULL
    - FOREIGN KEY (rule_values) REFERENCES rule_values(pkey)
    - FOREIGN KEY (rule_group) REFERENCES rule_group(pkey)

## Table: rule_rewards_mapping
  Table: rule_rewards_mapping
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - pointsForAmount (INTEGER) NULL
    - cardType_pkey (BIGINT) NULL
    - entity_customer (BIGINT) NULL
    - rule (BIGINT) NULL
    - disallowedMcc (VARCHAR(45)) NULL
    - FOREIGN KEY (cardType_pkey) REFERENCES card_type(pkey)
    - FOREIGN KEY (entity_customer) REFERENCES business_entity(pkey)
    - FOREIGN KEY (rule) REFERENCES credit_rule_configuration(pkey)

## Table: rule_values
  Table: rule_values
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - rule_value_fromformat (VARCHAR(255)) NULL
    - rule_value (VARCHAR(255)) NULL
    - rule_value_toformat (VARCHAR(255)) NULL
    - rule_value_name (VARCHAR(255)) NULL
    - rule_value_type (VARCHAR(255)) NULL

## Table: rupay_authorization_message
  Table: rupay_authorization_message
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - accountIdentification1 (VARCHAR(255)) NULL
    - accountIdentification2 (VARCHAR(255)) NULL
    - acquiringCountryCode (VARCHAR(255)) NULL
    - acquiringInstitutionCode (VARCHAR(255)) NULL
    - additionalAmount (VARCHAR(255)) NULL
    - additionalResponseData (VARCHAR(255)) NULL
    - adviceReasonCode (VARCHAR(255)) NULL
    - authorizationIdResponse (VARCHAR(255)) NULL
    - cardAcceptorId (VARCHAR(255)) NULL
    - cardAcceptorNameLocation (VARCHAR(255)) NULL
    - cardAcceptorTerminalId (VARCHAR(255)) NULL
    - cardHolderBillingAmount (VARCHAR(255)) NULL
    - cardSeqNumber (VARCHAR(255)) NULL
    - cardholderBillingConversionRate (VARCHAR(255)) NULL
    - cardholderBillingCurrencyCode (VARCHAR(255)) NULL
    - conversionDate (VARCHAR(255)) NULL
    - dateLocalTransaction (VARCHAR(255)) NULL
    - dateTimeTransaction (VARCHAR(255)) NULL
    - expiryDate (VARCHAR(255)) NULL
    - feesAmount (VARCHAR(255)) NULL
    - forwardingInstitutionCode (VARCHAR(255)) NULL
    - mcc (VARCHAR(255)) NULL
    - networkManagementCode (VARCHAR(255)) NULL
    - pan (VARCHAR(255)) NULL
    - pointOfServiceConditionCode (VARCHAR(255)) NULL
    - posDataCode (VARCHAR(255)) NULL
    - posEntryMode (VARCHAR(255)) NULL
    - processingCode (VARCHAR(255)) NULL
    - replacementAmount (VARCHAR(255)) NULL
    - responseCode (VARCHAR(255)) NULL
    - rrn (VARCHAR(255)) NULL
    - serviceConditionCode (VARCHAR(255)) NULL
    - settlementAmount (VARCHAR(255)) NULL
    - settlementConversionRate (VARCHAR(255)) NULL
    - settlementCurrencyCode (VARCHAR(255)) NULL
    - settlementDate (VARCHAR(255)) NULL
    - stan (VARCHAR(255)) NULL
    - timeLocalTransaction (VARCHAR(255)) NULL
    - transactionAmount (VARCHAR(255)) NULL
    - transactionCurrencyCode (VARCHAR(255)) NULL
    - mti (VARCHAR(255)) NULL
    - updated (INTEGER) NULL
    - kitNo (VARCHAR(255)) NULL
    - description (VARCHAR(255)) NULL
    - originalDataElement (VARCHAR(50)) NULL
    - encryptedHexCardNo (VARCHAR(100)) NULL
    - panSerialNumber (VARCHAR(20)) NULL
    - isTokenized (TINYINT) NULL
    - authentication (JSON) NULL
    - ecomAcsTranId (VARCHAR(255)) NULL
    - eciIndicator (VARCHAR(10)) NULL

## Table: rupay_billing_details
  Table: rupay_billing_details
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - billNo (VARCHAR(255)) NULL
    - consumerId (VARCHAR(255)) NULL
    - convenienceFeePercentage (VARCHAR(255)) NULL
    - loyalityNumber (VARCHAR(255)) NULL
    - merchantAccountNumber (VARCHAR(255)) NULL
    - merchantIfscCode (VARCHAR(255)) NULL
    - mobileNo (VARCHAR(255)) NULL
    - payloadFormIndicator (VARCHAR(255)) NULL
    - pointOfInitiationMethod (VARCHAR(255)) NULL
    - purpose (VARCHAR(255)) NULL
    - refernceId (VARCHAR(255)) NULL
    - remitterInstrumentId (VARCHAR(255)) NULL
    - remitterInstrumentType (VARCHAR(255)) NULL
    - remitterName (VARCHAR(255)) NULL
    - storeId (VARCHAR(255)) NULL
    - tipOrConvenienceFeeAmount (VARCHAR(255)) NULL
    - tipOrConvenienceFeeIndicator (VARCHAR(255)) NULL

## Table: rupay_issuer_request
  Table: rupay_issuer_request
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - acquiringInstitutionCode (VARCHAR(255)) NULL
    - cardAcceptorId (VARCHAR(255)) NULL
    - cardAcceptorName (VARCHAR(255)) NULL
    - cardAcceptorTerminalId (VARCHAR(255)) NULL
    - fraudScore (VARCHAR(255)) NULL
    - mcc (VARCHAR(255)) NULL
    - pan (VARCHAR(255)) NULL
    - panMode (VARCHAR(255)) NULL
    - posConditionCode (VARCHAR(255)) NULL
    - posEntryCode (VARCHAR(255)) NULL
    - productCode (VARCHAR(255)) NULL
    - senderCardNumber (VARCHAR(255)) NULL
    - tranId (VARCHAR(255)) NULL
    - txnAmount (DECIMAL(19, 2)) NULL
    - bill_fkey (BIGINT) NULL
    - pos_fkey (BIGINT) NULL
    - rrn (VARCHAR(255)) NULL
    - stan (VARCHAR(255)) NULL
    - reqTranId (VARCHAR(255)) NULL
    - kitNo (VARCHAR(255)) NULL
    - FOREIGN KEY (bill_fkey) REFERENCES rupay_billing_details(pkey)
    - FOREIGN KEY (pos_fkey) REFERENCES rupay_pos_data(pkey)

## Table: rupay_issuer_response
  Table: rupay_issuer_response
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - action (VARCHAR(255)) NULL
    - authCode (VARCHAR(255)) NULL
    - responseCode (VARCHAR(255)) NULL
    - retrivalReferenceNo (VARCHAR(255)) NULL
    - status (VARCHAR(255)) NULL
    - tranId (VARCHAR(255)) NULL
    - txnId (VARCHAR(255)) NULL
    - request_fkey (BIGINT) NULL
    - FOREIGN KEY (request_fkey) REFERENCES rupay_issuer_request(pkey)

## Table: rupay_pos_data
  Table: rupay_pos_data
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - cardCaptureCapability (VARCHAR(255)) NULL
    - cardDataInputCapability (VARCHAR(255)) NULL
    - cardDataInputMode (VARCHAR(255)) NULL
    - cardDataOutputCapability (VARCHAR(255)) NULL
    - cardPresentData (VARCHAR(255)) NULL
    - cardholderAuthenticationCapability (VARCHAR(255)) NULL
    - cardholderAuthenticationEntity (VARCHAR(255)) NULL
    - cardholderAuthenticationMethod (VARCHAR(255)) NULL
    - cardholderPresentData (VARCHAR(255)) NULL
    - merchantAddressPosition (VARCHAR(255)) NULL
    - pinCaptureCapability (VARCHAR(255)) NULL
    - terminalDataOutputCapability (VARCHAR(255)) NULL
    - terminalOperationEnvironment (VARCHAR(255)) NULL
    - zipCodePosition (VARCHAR(255)) NULL

## Table: scheme_info
  Table: scheme_info
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - entityId (VARCHAR(255)) NULL
    - productScheme (VARCHAR(255)) NULL
    - productId (VARCHAR(255)) NULL
    - schemeId (VARCHAR(255)) NULL
    - schemeDescription (VARCHAR(255)) NULL

## Table: security_key
  Table: security_key
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - iv (VARCHAR(255)) NULL
    - key_byte1 (VARCHAR(255)) NULL
    - key_string (VARCHAR(255)) NULL
    - key_version (VARCHAR(255)) NULL
    - salt (VARCHAR(255)) NULL

## Table: service_request
  Table: service_request
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - absolute (BIT) NULL
    - amount (DOUBLE) NULL
    - card_category (VARCHAR(255)) NULL
    - entity_id (VARCHAR(255)) NULL
    - external_transaction_id (VARCHAR(255)) NULL
    - fees (DOUBLE) NULL
    - payment_status (INTEGER) NULL
    - to_card_network_type (VARCHAR(255)) NULL
    - to_card_number (VARCHAR(255)) NULL
    - txn_type (VARCHAR(255)) NULL

## Table: session_tokens
  Table: session_tokens
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - token (TEXT) NULL
    - expiry_time (DATETIME) NULL
    - provider (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL

## Table: settlement_request
  Table: settlement_request
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(20) COLLATE "utf8mb4_unicode_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - entity_id (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - offer_amount (DOUBLE) NULL
    - entry_date (DATETIME) NULL
    - expiry_date (DATETIME) NULL
    - reason (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - status (VARCHAR(100) COLLATE "utf8mb4_unicode_ci") NULL
    - message (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - inducer (VARCHAR(100) COLLATE "utf8mb4_unicode_ci") NULL
    - settlement_status (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL

## Table: shedlock
  Table: shedlock
    - name (VARCHAR(64) COLLATE "latin1_swedish_ci") NOT NULL
    - lock_until (TIMESTAMP) NULL
    - locked_at (TIMESTAMP) NULL
    - locked_by (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL

## Table: sms_balance_sent
  Table: sms_balance_sent
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - from_mobile_no (VARCHAR(255)) NULL
    - to_mobile_no (VARCHAR(255)) NULL
    - version (BIGINT) NULL

## Table: special_dates
  Table: special_dates
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - customer_fkey (BIGINT) NULL
    - date (DATETIME) NULL
    - date_type (INTEGER) NULL

## Table: spend_report
  Table: spend_report
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - statement_customer_mapping_fkey (BIGINT) NULL
    - customer_fkey (BIGINT) NULL
    - total_credit (DOUBLE) NULL
    - total_debit (DOUBLE) NULL
    - emi_debit (DOUBLE) NULL
    - emi_principle (DOUBLE) NULL
    - emi_interest (DOUBLE) NULL
    - emi_other_charges (DOUBLE) NULL
    - emi_limit_blocked_amount (DOUBLE) NULL
    - tax (DOUBLE) NULL
    - other_charges (DOUBLE) NULL
    - cash (DOUBLE) NULL
    - purchase (DOUBLE) NULL
    - fees (DOUBLE) NULL
    - interest (DOUBLE) NULL
    - interest_waivedoff (DOUBLE) NULL
    - limit_available (DOUBLE) NULL
    - excess_amount (DOUBLE) NULL
    - masked_card_number (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - kit_number (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - is_billing_entity (BIT) NULL
    - spend_report_date (DATETIME) NULL
    - spend_report_file_name (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - is_notification_sent (BIT) NULL
    - is_pdf_required (BIT) NULL
    - FOREIGN KEY (customer_fkey) REFERENCES business_entity(pkey)
    - FOREIGN KEY (statement_customer_mapping_fkey) REFERENCES statement_customer_mapping(pkey)

## Table: stage_pg_transaction
  Table: stage_pg_transaction
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - status (VARCHAR(255)) NULL
    - entity_fkey (BIGINT) NULL
    - pg_response_fkey (BIGINT) NULL
    - FOREIGN KEY (pg_response_fkey) REFERENCES Pg_Response(pkey)
    - FOREIGN KEY (entity_fkey) REFERENCES business_entity(pkey)

## Table: statement_apportionment_history
  Table: statement_apportionment_history
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - customer_fkey (BIGINT) NULL
    - pre_balance (DOUBLE) NULL
    - post_balance (DOUBLE) NULL
    - statement_due_type (VARCHAR(255)) NULL
    - statement_mapping (BIGINT) NULL
    - credit_txn (BIGINT) NULL
    - repayment_type (VARCHAR(255)) NULL
    - knock_off_date (DATE) NULL
    - knock_off_amount (DOUBLE) NULL
    - FOREIGN KEY (statement_mapping) REFERENCES statement_customer_mapping(pkey)

## Table: statement_customer_mapping
  Table: statement_customer_mapping
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - cash (DOUBLE) NULL
    - current_statement_amount (DOUBLE) NULL
    - customer_due_date (DATETIME) NULL
    - customer_fkey (BIGINT) NULL
    - due_date (DATETIME) NULL
    - emi_debit (DOUBLE) NULL
    - emi_interest (DOUBLE) NULL
    - emi_limit_blocked_amount (DOUBLE) NULL
    - emi_other_charges (DOUBLE) NULL
    - emi_principle (DOUBLE) NULL
    - interest (DOUBLE) NULL
    - interest_waivedoff (DOUBLE) NULL
    - last_statement_balance (DOUBLE) NULL
    - min_due (DOUBLE) NULL
    - other_charges (DOUBLE) NULL
    - statement_notification (INTEGER) NULL
    - purchase (DOUBLE) NULL
    - revolver (BIT) NULL
    - reward_points_accumulated (VARCHAR(255)) NULL
    - reward_points_last_stmt (VARCHAR(255)) NULL
    - reward_points_lapsed (VARCHAR(255)) NULL
    - reward_points_total (VARCHAR(255)) NULL
    - sms_notification_sent (INTEGER) NULL
    - statement_date (DATETIME) NULL
    - statement_date_mmyyyy (VARCHAR(255)) NULL
    - physical_statement_request (INTEGER) NULL
    - stmt_file_name (VARCHAR(255)) NULL
    - total_credit (DOUBLE) NULL
    - total_debit (DOUBLE) NULL
    - tax (DOUBLE) NULL
    - statement_balance (DOUBLE) NULL
    - start_date (DATETIME) NULL
    - amt_converted_to_emi (DOUBLE) NULL
    - statement_date_revolver_level (INTEGER) NULL
    - due_date_revolver_level (INTEGER) NULL
    - fees (DOUBLE) NULL
    - statement_id (VARCHAR(255)) NULL
    - limit_available (DOUBLE) NULL
    - accounting_status (VARCHAR(45)) NULL
    - excess_amount (DOUBLE) NULL
    - masked_card_number (VARCHAR(255)) NULL
    - kit_number (VARCHAR(255)) NULL
    - min_due_balance (DOUBLE) NULL
    - dispute_credit (DOUBLE) NULL
    - statement_meta_data (JSON) NULL
    - carry_forward_fees (DOUBLE) NULL

## Table: statement_date_request
  Table: statement_date_request
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - entity_id (VARCHAR(255)) NULL
    - previous_statement_day (VARCHAR(255)) NULL
    - statement_day (INTEGER) NULL
    - due_day (INTEGER) NULL
    - due_day_type (VARCHAR(255)) NULL
    - apply_to_existing_cards (TINYINT) NULL
    - status (INTEGER) NULL

## Table: statement_due_history
  Table: statement_due_history
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - customer_fkey (BIGINT) NULL
    - statement_month (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - due_date (DATETIME) NULL
    - min_due (DOUBLE) NULL
    - total_due (DOUBLE) NULL
    - minDue_paid_before_due (BIT) NULL
    - minDue_paid (INTEGER) NULL
    - repayments (DOUBLE) NULL
    - statement_mapping (BIGINT) NULL
    - late_fee_charged (BIGINT) NULL
    - late_fee_updated_date (DATE) NULL

## Table: statement_transactions
  Table: statement_transactions
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - account_no (VARCHAR(255)) NULL
    - acquirer_id (VARCHAR(255)) NULL
    - auth_code (VARCHAR(255)) NULL
    - balance_amount (DOUBLE) NULL
    - billed (BIT) NULL
    - transaction_bucket (BIGINT) NULL
    - bucket_from_balance (DOUBLE) NULL
    - bucket_to_balance (DOUBLE) NULL
    - business_fkey (BIGINT) NULL
    - card_no (VARCHAR(255)) NULL
    - country (VARCHAR(255)) NULL
    - customer_bucket (BIGINT) NULL
    - customer_fkey (BIGINT) NULL
    - ext_txn_id (VARCHAR(255)) NULL
    - int_txn_id (VARCHAR(255)) NULL
    - interest_amount (DOUBLE) NULL
    - interest_calculated_from (DATETIME) NULL
    - interest_rate (DOUBLE) NULL
    - interest_calculated_to (DATETIME) NULL
    - interest_waived (DOUBLE) NULL
    - international (VARCHAR(255)) NULL
    - kit_no (VARCHAR(255)) NULL
    - knocked_off (INTEGER) NULL
    - mcc (VARCHAR(255)) NULL
    - merchant_id (VARCHAR(255)) NULL
    - merchant_location (VARCHAR(255)) NULL
    - merchant_name (VARCHAR(255)) NULL
    - parent_transaction (BIGINT) NULL
    - reward_points (INTEGER) NULL
    - reward_push_status (INTEGER) NULL
    - rrn (VARCHAR(255)) NULL
    - service_tax (DOUBLE) NULL
    - stan (VARCHAR(255)) NULL
    - terminal_id (VARCHAR(255)) NULL
    - transaction_date (DATETIME) NULL
    - transaction_amount (DOUBLE) NULL
    - txn_type (VARCHAR(255)) NULL
    - txn_crncy_cde (VARCHAR(255)) NULL
    - txn_customer_fkey (BIGINT) NULL
    - txn_origin (VARCHAR(255)) NULL
    - txn_sub_type (VARCHAR(255)) NULL
    - txn_description (VARCHAR(255)) NULL
    - universal_crncy_amt (VARCHAR(255)) NULL
    - wallet_crncy_cde (VARCHAR(255)) NULL
    - statement_mapping (BIGINT) NULL
    - avg_monthly_spend (DECIMAL(12, 2)) NULL
    - loan_id (VARCHAR(255)) NULL
    - txn_sub_code (INTEGER) NULL
    - lien_amount (DOUBLE) NULL
    - accounting_status (VARCHAR(45)) NULL
    - min_due_percentage (DOUBLE) NULL
    - billing_date (DATETIME) NULL
    - last_modified_date (DATETIME) NULL
    - over_limit_balance (DOUBLE) NULL
    - short_ext_txn_id (VARCHAR(36)) NULL
    - FOREIGN KEY (statement_mapping) REFERENCES statement_customer_mapping(pkey)

## Table: statement_transactions_AUD
  Table: statement_transactions_AUD
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - account_no (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - acquirer_id (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - auth_code (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - balance_amount (DOUBLE) NULL
    - billed (BIT) NULL
    - transaction_bucket (BIGINT) NULL
    - bucket_from_balance (DOUBLE) NULL
    - bucket_to_balance (DOUBLE) NULL
    - business_fkey (BIGINT) NULL
    - card_no (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - country (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - customer_bucket (BIGINT) NULL
    - customer_fkey (BIGINT) NULL
    - ext_txn_id (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - int_txn_id (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - interest_amount (DOUBLE) NULL
    - interest_calculated_from (DATETIME) NULL
    - interest_rate (DOUBLE) NULL
    - interest_calculated_to (DATETIME) NULL
    - interest_waived (DOUBLE) NULL
    - international (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - kit_no (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - knocked_off (INTEGER) NULL
    - mcc (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - merchant_id (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - merchant_location (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - merchant_name (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - parent_transaction (BIGINT) NULL
    - reward_points (INTEGER) NULL
    - reward_push_status (INTEGER) NULL
    - rrn (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - service_tax (DOUBLE) NULL
    - stan (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - terminal_id (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - transaction_date (DATETIME) NULL
    - transaction_amount (DOUBLE) NULL
    - txn_type (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - txn_crncy_cde (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - txn_customer_fkey (BIGINT) NULL
    - txn_origin (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - txn_sub_type (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - txn_description (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - universal_crncy_amt (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - wallet_crncy_cde (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - statement_mapping (BIGINT) NULL
    - loan_id (VARCHAR(255) COLLATE "utf8mb4_general_ci") NULL
    - txn_sub_code (INTEGER) NULL
    - accounting_status (VARCHAR(45) COLLATE "utf8mb4_general_ci") NULL
    - min_due_percentage (DOUBLE) NULL
    - lien_amount (DOUBLE) NULL
    - billing_date (DATETIME) NULL
    - over_limit_balance (DOUBLE) NULL
    - short_ext_txn_id (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - REV (INTEGER) NOT NULL
    - REVTYPE (TINYINT) NOT NULL
    - FOREIGN KEY (statement_mapping) REFERENCES statement_customer_mapping(pkey)
    - FOREIGN KEY (customer_fkey) REFERENCES business_entity(pkey)

## Table: sub_limit
  Table: sub_limit
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - absolute (BIT) NULL
    - fee (DOUBLE) NULL
    - maxAmount (DOUBLE) NULL
    - maxLimit (DOUBLE) NULL
    - maxFee (DOUBLE) NULL
    - minAmount (DOUBLE) NULL
    - minFee (DOUBLE) NULL
    - subLimitType (VARCHAR(255)) NULL
    - bucket (BIGINT) NULL
    - FOREIGN KEY (bucket) REFERENCES buckets(pkey)

## Table: sub_txn_type_config
  Table: sub_txn_type_config
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - decimal_places (INTEGER) NULL
    - rounding_mode (VARCHAR(255)) NULL
    - txn_sub_code (INTEGER) NULL
    - tax_precentage (DOUBLE) NULL

## Table: tag_group
  Table: tag_group
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - binType (INTEGER) NULL
    - customer (VARCHAR(255)) NULL
    - issuerIdentificationNumber (VARCHAR(255)) NULL
    - issuerName (VARCHAR(255)) NULL
    - m2p (VARCHAR(255)) NULL
    - merchant (VARCHAR(255)) NULL
    - onUsMapping (VARCHAR(255)) NULL
    - priority (INTEGER) NULL
    - issuerBank (VARCHAR(255)) NULL
    - productCode (VARCHAR(255)) NULL
    - tenant (VARCHAR(255)) NULL

## Table: temp_kit
  Table: temp_kit
    - id (BIGINT) NOT NULL
    - kit_no (VARCHAR(255)) NOT NULL
    - enc_card_no (LONGBLOB) NULL
    - encryptedHexCardNo (VARCHAR(255)) NULL
    - new_encrypted_card_no (JSON) NULL
    - new_encrypted_card_hash (VARCHAR(255)) NULL

## Table: temp_txn_mapping_table
  Table: temp_txn_mapping_table
    - pkey (BIGINT) NOT NULL
    - ext_txn_id (VARCHAR(255)) NULL
    - oldTxnType (INTEGER) NULL
    - newTxnType (INTEGER) NULL

## Table: tenant
  Table: tenant
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - business (VARCHAR(255)) NULL
    - creditDbVersion (VARCHAR(255)) NULL
    - dbVersion (VARCHAR(255)) NULL
    - dbpwd (VARCHAR(255)) NULL
    - dburl (VARCHAR(255)) NULL
    - dbuser (VARCHAR(255)) NULL
    - encryptionkey (VARCHAR(255)) NULL
    - keyIndex (VARCHAR(255)) NULL
    - maxPoolSize (INTEGER) NULL
    - minPoolSize (INTEGER) NULL
    - enabledEncryption (BIT) NULL
    - isCardEncryptionEnabled (BIT) NULL

## Table: tenant_logs
  Table: tenant_logs
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - tenant (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - message (TEXT COLLATE "utf8mb4_unicode_ci") NULL
    - forDate (DATE) NULL
    - tenantStatus (INTEGER) NULL

## Table: tenant_state_codes
  Table: tenant_state_codes
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - cibil_state (VARCHAR(255)) NULL
    - state_code (VARCHAR(255)) NULL
    - tenant_state (VARCHAR(255)) NULL

## Table: time_bound_configurations
  Table: time_bound_configurations
    - pkey (BIGINT) NOT NULL
    - config_type (VARCHAR(50)) NOT NULL
    - config_table (VARCHAR(50)) NULL
    - config_subtype (VARCHAR(100)) NOT NULL
    - config_value (JSON) NOT NULL
    - effective_start_date (TIMESTAMP) NOT NULL
    - effective_end_date (TIMESTAMP) NULL
    - status (VARCHAR(20)) NOT NULL
    - reference_id (VARCHAR(255)) NOT NULL
    - description (TEXT) NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL

## Table: token_card_holder_information
  Table: token_card_holder_information
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - city (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - country_code (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - cvv2 (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - expiry_date (DATETIME) NULL
    - high_value_customer (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - line1 (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - line2 (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - line3 (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - name (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - postal_code (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - pan (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - risk_assessment_score (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - state (VARCHAR(255) COLLATE "utf8mb4_bin") NULL

## Table: token_device_information
  Table: token_device_information
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - device_brand (VARCHAR(255)) NULL
    - device_id (VARCHAR(255)) NULL
    - device_id_type (VARCHAR(255)) NULL
    - device_ip (VARCHAR(255)) NULL
    - device_language_code (VARCHAR(255)) NULL
    - device_location (VARCHAR(255)) NULL
    - device_oem (VARCHAR(255)) NULL
    - device_model (VARCHAR(255)) NULL
    - device_name (VARCHAR(255)) NULL
    - device_number (VARCHAR(255)) NULL
    - device_type (VARCHAR(255)) NULL
    - device_source (VARCHAR(255)) NULL
    - os_build (VARCHAR(255)) NULL
    - os_type (VARCHAR(255)) NULL
    - os_version (VARCHAR(255)) NULL
    - token_protection_method (VARCHAR(255)) NULL
    - device_index (VARCHAR(50)) NULL
    - token_protection_mothod (VARCHAR(255)) NULL

## Table: token_events
  Table: token_events
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - action_code (VARCHAR(255)) NULL
    - api (VARCHAR(255)) NULL
    - corporate (VARCHAR(255)) NULL
    - event_type (VARCHAR(255)) NULL
    - message (VARCHAR(1024)) NULL
    - message_code (VARCHAR(255)) NULL
    - pan_reference_id (VARCHAR(255)) NULL
    - provider (VARCHAR(255)) NULL
    - tenant (VARCHAR(255)) NULL
    - token_reference_id (VARCHAR(255)) NULL
    - token_requestor_id (VARCHAR(255)) NULL
    - network (VARCHAR(50)) NULL
    - conversation_id (VARCHAR(255)) NULL
    - error_message (VARCHAR(255)) NULL
    - pan_source (VARCHAR(255)) NULL
    - wallet_id (VARCHAR(255)) NULL
    - stip_reason_code (VARCHAR(50)) NULL
    - correlation_id (VARCHAR(50)) NULL
    - frm_tran_id (VARCHAR(255)) NULL

## Table: token_merchants
  Table: token_merchants
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "utf8mb4_0900_ai_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "utf8mb4_0900_ai_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - TRIDAssignedDate (DATETIME) NULL
    - requesterId (VARCHAR(255) COLLATE "utf8mb4_0900_ai_ci") NULL
    - requesterName (VARCHAR(255) COLLATE "utf8mb4_0900_ai_ci") NULL
    - requesterType (VARCHAR(255) COLLATE "utf8mb4_0900_ai_ci") NULL
    - requesterUrl (VARCHAR(255) COLLATE "utf8mb4_0900_ai_ci") NULL
    - typeCode (VARCHAR(255) COLLATE "utf8mb4_0900_ai_ci") NULL
    - typeName (VARCHAR(255) COLLATE "utf8mb4_0900_ai_ci") NULL

## Table: token_risk_information
  Table: token_risk_information
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - account_holder_name (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - account_to_device_binding_age (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - active_tokens_on_all_device_for_account (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - days_since_consumer_data_last_account_change (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - days_since_last_account_activity (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - device_bluetooth_mac (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - device_country (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - device_imei (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - device_lost_mode (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - device_serial_number (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - device_time_zone (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - device_time_zone_setting (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - device_with_active_tokens (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - distinct_card_holder_names (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - issuer_special_condition_codes (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - number_of_active_tokens (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - number_of_transactions_in_last_12months (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - os_id (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - provisioning_attempts_on_device_in_24hours (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - risk_assessment_score (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - sim_serial_no (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - suspended_cards_in_account (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - user_account_age (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - visa_token_decisioning (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - visa_token_score (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - wallet_account_age (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - wallet_account_country (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - wallet_account_holder_card_name_match (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - wallet_provider_account_score (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - wallet_provider_device_score (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - wallet_provider_pan_age (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - wallet_provider_reason_codes (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - wallet_provider_risk_assesment (VARCHAR(255) COLLATE "utf8mb4_bin") NULL
    - wallet_provider_risk_assessment_version (VARCHAR(255) COLLATE "utf8mb4_bin") NULL

## Table: token_rules
  Table: token_rules
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (TINYINT) NULL
    - version (BIGINT) NULL
    - module (VARCHAR(100)) NOT NULL
    - rule_type (VARCHAR(100)) NULL
    - rule_namespace (VARCHAR(256)) NOT NULL
    - rule_id (VARCHAR(512)) NOT NULL
    - rule_condition (VARCHAR(2000)) NULL
    - action (VARCHAR(2000)) NULL
    - priority (INTEGER) NULL
    - description (VARCHAR(1000)) NULL
    - status (TINYINT) NULL

## Table: token_rules_whitelist
  Table: token_rules_whitelist
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (TINYINT) NULL
    - version (BIGINT) NULL
    - rule_fkey (BIGINT) NOT NULL
    - type (VARCHAR(256)) NOT NULL
    - type_value (VARCHAR(256)) NOT NULL
    - from_date (DATETIME) NOT NULL
    - to_date (DATETIME) NOT NULL
    - description (VARCHAR(1000)) NULL
    - status (TINYINT) NULL
    - FOREIGN KEY (rule_fkey) REFERENCES token_rules(pkey)

## Table: token_transactions
  Table: token_transactions
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - activation_code (VARCHAR(255)) NULL
    - activation_code_attempts (VARCHAR(255)) NULL
    - activation_code_expiry (VARCHAR(255)) NULL
    - bound_device_index (VARCHAR(255)) NULL
    - cumulative_amount (VARCHAR(255)) NULL
    - device_on_txn (VARCHAR(255)) NULL
    - elapsed_time_to_live (VARCHAR(255)) NULL
    - last_updated (VARCHAR(255)) NULL
    - network (VARCHAR(255)) NULL
    - network_txn_pkey (BIGINT) NULL
    - no_of_activation_codes_used (VARCHAR(255)) NULL
    - no_of_active_tokens (VARCHAR(255)) NULL
    - no_of_inactive_tokens (VARCHAR(255)) NULL
    - no_of_suspended_tokens (VARCHAR(255)) NULL
    - no_of_txns (VARCHAR(255)) NULL
    - pan (VARCHAR(255)) NULL
    - pan_reference_id (VARCHAR(255)) NULL
    - token (VARCHAR(255)) NULL
    - token_assurance_level (VARCHAR(255)) NULL
    - token_authentication_amount (VARCHAR(255)) NULL
    - token_authentication_factorA (VARCHAR(255)) NULL
    - token_authentication_factorB (VARCHAR(255)) NULL
    - token_expiry (VARCHAR(255)) NULL
    - token_refernce_id (VARCHAR(255)) NULL
    - token_requestor_id (VARCHAR(255)) NULL
    - token_service_provider (VARCHAR(255)) NULL
    - token_status (VARCHAR(255)) NULL
    - token_type (VARCHAR(255)) NULL
    - token_user_application_type (VARCHAR(255)) NULL
    - token_user_identifier (VARCHAR(255)) NULL
    - total_inquiry_tokens (VARCHAR(255)) NULL
    - visa_token_decisioning (VARCHAR(255)) NULL
    - visa_token_score (VARCHAR(255)) NULL
    - kitNo (VARCHAR(50)) NULL

## Table: token_wallet
  Table: token_wallet
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - client_wallet_account_id (VARCHAR(255)) NULL
    - wallet_account_email_address_hash (VARCHAR(50)) NULL
    - token_status_update_date (DATETIME) NULL
    - token_no_of_active_tokens_pan (INTEGER) NULL
    - token_no_of_inactive_tokens_pan (INTEGER) NULL
    - token_no_of_suspended_tokens_pan (INTEGER) NULL
    - pan_reference_id (VARCHAR(255)) NULL
    - token (VARCHAR(255)) NULL
    - token_activation_date (DATETIME) NULL
    - token_assurance_level (VARCHAR(255)) NULL
    - token_deactivation_date (DATETIME) NULL
    - token_expiry_date (DATETIME) NULL
    - token_reference_id (VARCHAR(255)) NULL
    - token_requestor_id (VARCHAR(255)) NULL
    - token_status (VARCHAR(255)) NULL
    - token_type (VARCHAR(255)) NULL
    - kit_fkey (BIGINT) NULL
    - card_holder_info_fkey (BIGINT) NULL
    - device_info_fkey (BIGINT) NULL
    - risk_info_fkey (BIGINT) NULL
    - token_last_event_status (VARCHAR(255)) NULL
    - merchant_id (VARCHAR(255)) NULL
    - merchant_name (VARCHAR(255)) NULL
    - tr_name (VARCHAR(255)) NULL
    - FOREIGN KEY (kit_fkey) REFERENCES kit(pkey)
    - FOREIGN KEY (card_holder_info_fkey) REFERENCES token_card_holder_information(pkey)
    - FOREIGN KEY (device_info_fkey) REFERENCES token_device_information(pkey)
    - FOREIGN KEY (risk_info_fkey) REFERENCES token_risk_information(pkey)

## Table: transaction
  Table: transaction
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - amount (DOUBLE) NULL
    - bank_tid (VARCHAR(255)) NULL
    - combinedTxnRef (BIGINT) NULL
    - description (VARCHAR(255)) NULL
    - ext_txn_id (VARCHAR(255)) NULL
    - fromWalletBalance (DOUBLE) NULL
    - otherPartyBusiness (VARCHAR(255)) NULL
    - otherPartyId (VARCHAR(255)) NULL
    - otherPartyName (VARCHAR(255)) NULL
    - toWalletBalance (DOUBLE) NULL
    - transactionFees (VARCHAR(255)) NULL
    - tx_status (INTEGER) NULL
    - tx_ref (BIGINT) NULL
    - txnOrigin (INTEGER) NULL
    - txnType (INTEGER) NULL
    - from_wallet (BIGINT) NULL
    - terminal_id (BIGINT) NULL
    - to_wallet (BIGINT) NULL
    - beneficiary_id (VARCHAR(255)) NULL
    - beneficiary_name (VARCHAR(255)) NULL
    - fromTransactionFees (VARCHAR(255)) NULL
    - toTransactionFees (VARCHAR(255)) NULL
    - bill_ref_no (VARCHAR(255)) NULL
    - sor_txn_id (VARCHAR(255)) NULL
    - acquirer_id (VARCHAR(255)) NULL
    - convertedAmount (DOUBLE) NULL
    - kit_no (VARCHAR(255)) NULL
    - mcc (VARCHAR(255)) NULL
    - auth_code (VARCHAR(255)) NULL
    - network_type (INTEGER) NULL
    - rrn (VARCHAR(255)) NULL
    - stan (VARCHAR(255)) NULL
    - acquirer_country_code (VARCHAR(255)) NULL
    - limit_currency_code (VARCHAR(255)) NULL
    - transaction_currency_code (VARCHAR(255)) NULL
    - channel_fkey (BIGINT) NULL
    - sub_txn_type (INTEGER) NULL
    - wallet (BIGINT) NULL
    - original_txn_id (VARCHAR(255)) NULL
    - txn_sub_category (VARCHAR(100)) NULL
    - conversionRate (DOUBLE) NULL
    - entityId (VARCHAR(50)) NULL
    - transactionAmount (DOUBLE) NULL
    - transaction_date (DATETIME) NULL
    - transaction_currency_string_code (VARCHAR(255)) NULL
    - isPinPresent (TINYINT) NULL
    - fullyAuthenticated (BIT) NULL
    - wallet_currency_code (VARCHAR(255)) NULL
    - wallet_currency_string_code (VARCHAR(255)) NULL
    - ncmc_spend_date (VARCHAR(100)) NULL
    - FOREIGN KEY (from_wallet) REFERENCES wallet(pkey)
    - FOREIGN KEY (terminal_id) REFERENCES business_entity(pkey)
    - FOREIGN KEY (to_wallet) REFERENCES wallet(pkey)

## Table: transaction_category
  Table: transaction_category
    - pkey (INTEGER) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - txnCategory (VARCHAR(255)) NULL
    - txnType (VARCHAR(255)) NULL

## Table: transaction_external_network_response
  Table: transaction_external_network_response
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - action (VARCHAR(255)) NULL
    - actionCode (VARCHAR(255)) NULL
    - approvalCode (VARCHAR(255)) NULL
    - errorMessage (VARCHAR(255)) NULL
    - feeProgramIndicator (VARCHAR(255)) NULL
    - merchantCategoryCode (VARCHAR(255)) NULL
    - responseCode (VARCHAR(255)) NULL
    - retrivalReferenceNo (VARCHAR(255)) NULL
    - status (VARCHAR(255)) NULL
    - transactionIdentifier (VARCHAR(255)) NULL
    - transmissionDateTime (VARCHAR(255)) NULL
    - txnId (VARCHAR(255)) NULL
    - transaction_fkey (BIGINT) NULL
    - FOREIGN KEY (transaction_fkey) REFERENCES transaction(pkey)

## Table: transaction_failed
  Table: transaction_failed
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - amount (DOUBLE) NULL
    - bank_tid (VARCHAR(255)) NULL
    - bill_ref_no (VARCHAR(255)) NULL
    - channel (VARCHAR(255)) NULL
    - combinedTxnRef (BIGINT) NULL
    - description (VARCHAR(255)) NULL
    - errorDescription (VARCHAR(255)) NULL
    - ext_txn_id (VARCHAR(255)) NULL
    - fieldErrors (VARCHAR(255)) NULL
    - from_entity_id (VARCHAR(255)) NULL
    - merchantData (VARCHAR(255)) NULL
    - otherPartyBusiness (VARCHAR(255)) NULL
    - otherPartyId (VARCHAR(255)) NULL
    - otherPartyName (VARCHAR(255)) NULL
    - productId (VARCHAR(255)) NULL
    - senderCardNo (VARCHAR(255)) NULL
    - tipAmount (DOUBLE) NULL
    - to_entity_id (VARCHAR(255)) NULL
    - transactionFees (VARCHAR(255)) NULL
    - tx_status (INTEGER) NULL
    - tx_ref (BIGINT) NULL
    - txnOrigin (INTEGER) NULL
    - txnType (INTEGER) NULL
    - yapcode (INTEGER) NULL
    - kitNo (VARCHAR(50)) NULL

## Table: transaction_fee
  Table: transaction_fee
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - ceiling_amount (DOUBLE) NULL
    - fee_amount (DOUBLE) NULL
    - fee_percentage (DOUBLE) NULL
    - floor_amount (DOUBLE) NULL
    - transaction_type (INTEGER) NULL
    - owner_fkey (BIGINT) NULL
    - FOREIGN KEY (owner_fkey) REFERENCES business_entity(pkey)

## Table: transaction_split
  Table: transaction_split
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - status (INTEGER) NULL
    - transaction_id (BIGINT) NULL

## Table: transaction_stage
  Table: transaction_stage
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - amount (DOUBLE) NULL
    - business_id (VARCHAR(255)) NULL
    - business (VARCHAR(255)) NULL
    - business_type (VARCHAR(255)) NULL
    - description (VARCHAR(255)) NULL
    - ext_txn_id (VARCHAR(255)) NULL
    - fromBalance (DOUBLE) NULL
    - fromBusinessId (VARCHAR(255)) NULL
    - from_entity_id (VARCHAR(255)) NULL
    - fromName (VARCHAR(255)) NULL
    - from_prd_id (VARCHAR(255)) NULL
    - otp (VARCHAR(255)) NULL
    - product_id (VARCHAR(255)) NULL
    - stageType (INTEGER) NULL
    - toBalance (DOUBLE) NULL
    - toBusinessId (VARCHAR(255)) NULL
    - to_entity_id (VARCHAR(255)) NULL
    - toName (VARCHAR(255)) NULL
    - txn_origin (INTEGER) NULL
    - tx_status (INTEGER) NULL
    - txn_type (INTEGER) NULL
    - tx_ref (BIGINT) NULL
    - txn_id (BIGINT) NULL
    - from_wallet_balance (DOUBLE) NULL
    - to_wallet_balance (DOUBLE) NULL
    - txnType (INTEGER) NULL
    - from_wallet (BIGINT) NULL
    - to_wallet (BIGINT) NULL
    - beneficiary_ifsc (VARCHAR(50)) NULL
    - beneficiary_account_no (VARCHAR(50)) NULL
    - beneficiary_account_type (VARCHAR(50)) NULL
    - transaction_fees (VARCHAR(50)) NULL

## Table: transaction_type
  Table: transaction_type
    - pkey (BIGINT) NOT NULL
    - deleted (BIT) NULL
    - enum_value (VARCHAR(25) COLLATE "utf8mb4_unicode_ci") NOT NULL
    - transaction_type (VARCHAR(200) COLLATE "utf8mb4_unicode_ci") NOT NULL
    - description (VARCHAR(200) COLLATE "utf8mb4_unicode_ci") NULL
    - creator (VARCHAR(255) COLLATE "utf8mb4_unicode_ci") NULL
    - created (DATETIME) NULL
    - changer (VARCHAR(20) COLLATE "utf8mb4_unicode_ci") NULL
    - changed (DATETIME) NULL
    - version (BIGINT) NULL

## Table: trip
  Table: trip
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - cardNumber (VARCHAR(255)) NULL
    - corporate (VARCHAR(255)) NULL
    - driverId (VARCHAR(255)) NULL
    - driverName (VARCHAR(255)) NULL
    - endDate (DATETIME) NULL
    - fasTagNumber (VARCHAR(255)) NULL
    - food (INTEGER) NULL
    - fromPlace (VARCHAR(255)) NULL
    - fuel (INTEGER) NULL
    - mobileNumber (VARCHAR(255)) NULL
    - modelName (VARCHAR(255)) NULL
    - noOfWheels (INTEGER) NULL
    - startDate (DATETIME) NULL
    - toPlace (VARCHAR(255)) NULL
    - toll (INTEGER) NULL
    - total (INTEGER) NULL
    - tripStatus (INTEGER) NULL
    - truckNumber (VARCHAR(255)) NULL
    - vehicleNumber (VARCHAR(255)) NULL

## Table: txn_free_limit
  Table: txn_free_limit
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - dailyFreeCount (INTEGER) NULL
    - monthlyFreeCount (INTEGER) NULL
    - productCode (VARCHAR(255)) NULL
    - totalFreeCount (INTEGER) NULL
    - transactionType (INTEGER) NULL
    - yearlyFreeCount (INTEGER) NULL
    - bin_fkey (BIGINT) NULL
    - fee_fkey (BIGINT) NULL
    - channel_fkey (BIGINT) NULL
    - onUs (BIT) NULL
    - entity_fkey (BIGINT) NULL
    - FOREIGN KEY (bin_fkey) REFERENCES bin_group(pkey)
    - FOREIGN KEY (channel_fkey) REFERENCES channel(pkey)
    - FOREIGN KEY (fee_fkey) REFERENCES fee(pkey)

## Table: txntype_channel_limit
  Table: txntype_channel_limit
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - dailyCount (DOUBLE) NULL
    - dailyLimit (DOUBLE) NULL
    - monthlyCount (DOUBLE) NULL
    - monthlyLimit (DOUBLE) NULL
    - quarterlyCount (DOUBLE) NULL
    - quarterlyLimit (DOUBLE) NULL
    - txnType (INTEGER) NULL
    - weeklyCount (DOUBLE) NULL
    - weeklyLimit (DOUBLE) NULL
    - yearlyCount (DOUBLE) NULL
    - yearlyLimit (DOUBLE) NULL
    - channel_fkey (BIGINT) NULL
    - maxTxnAmt (DOUBLE) NULL
    - minTxnAmt (DOUBLE) NULL
    - customer_fkey (BIGINT) NULL
    - mcc (BIGINT) NULL
    - transactionUsageType (INTEGER) NULL
    - kit_fkey (BIGINT) NULL
    - FOREIGN KEY (channel_fkey) REFERENCES channel(pkey)
    - FOREIGN KEY (kit_fkey) REFERENCES kit(pkey)

## Table: upi_receive_request
  Table: upi_receive_request
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - addr (VARCHAR(255)) NULL
    - approvalNum (VARCHAR(255)) NULL
    - custRef (VARCHAR(255)) NULL
    - errCode (VARCHAR(255)) NULL
    - network_type (VARCHAR(255)) NULL
    - note (VARCHAR(255)) NULL
    - refId (VARCHAR(255)) NULL
    - regName (VARCHAR(255)) NULL
    - reqMsgId (VARCHAR(255)) NULL
    - respCode (VARCHAR(255)) NULL
    - result (VARCHAR(255)) NULL
    - settAmount (VARCHAR(255)) NULL
    - settCurrency (VARCHAR(255)) NULL
    - ts (VARCHAR(255)) NULL
    - txnid (VARCHAR(255)) NULL
    - type (VARCHAR(255)) NULL
    - custAddr (VARCHAR(255)) NULL

## Table: user_consents
  Table: user_consents
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - corporate (VARCHAR(255)) NULL
    - entity_id (VARCHAR(255) COLLATE "latin1_swedish_ci") NULL
    - consents (INTEGER) NULL
    - consent_via (INTEGER) NULL
    - consent_status (BIT) NULL
    - consent_date (DATETIME) NULL
    - consent_active_till (DATETIME) NULL
    - field_name (VARCHAR(255)) NULL
    - field_value (VARCHAR(255)) NULL

## Table: user_functionality_block
  Table: user_functionality_block
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - is_blocked (BIT) NULL
    - transaction_type (INTEGER) NULL
    - business_entity_fkey (BIGINT) NULL
    - FOREIGN KEY (business_entity_fkey) REFERENCES business_entity(pkey)

## Table: virtualaccount_creation_register
  Table: virtualaccount_creation_register
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - bankId (VARCHAR(255)) NULL
    - accountNum (VARCHAR(255)) NULL
    - entityId (VARCHAR(255)) NULL
    - virtualAccNum (VARCHAR(255)) NULL
    - cifNum (VARCHAR(255)) NULL
    - status (VARCHAR(255)) NULL
    - corpId (VARCHAR(255)) NULL
    - corporateCredit (BIT) NULL
    - result (VARCHAR(255)) NULL
    - uniqTxnId (VARCHAR(255)) NULL
    - kitNo (VARCHAR(50)) NULL
    - customerName (VARCHAR(150)) NULL
    - retryCount (INTEGER) NULL

## Table: visa_authorization_message
  Table: visa_authorization_message
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - accountIdentification1 (VARCHAR(255)) NULL
    - accountIdentification2 (VARCHAR(255)) NULL
    - acquiringCountryCode (VARCHAR(255)) NULL
    - acquiringInstitutionCode (VARCHAR(255)) NULL
    - additionalAmount (VARCHAR(255)) NULL
    - additionalResponseData (VARCHAR(255)) NULL
    - adviceReasonCode (VARCHAR(255)) NULL
    - authorizationIdResponse (VARCHAR(255)) NULL
    - cardAcceptorId (VARCHAR(255)) NULL
    - cardAcceptorNameLocation (VARCHAR(255)) NULL
    - cardAcceptorTerminalId (VARCHAR(255)) NULL
    - cardHolderBillingAmount (VARCHAR(255)) NULL
    - cardSeqNumber (VARCHAR(255)) NULL
    - cardholderBillingConversionRate (VARCHAR(255)) NULL
    - cardholderBillingCurrencyCode (VARCHAR(255)) NULL
    - conversionDate (VARCHAR(255)) NULL
    - dateLocalTransaction (VARCHAR(255)) NULL
    - dateTimeTransaction (VARCHAR(255)) NULL
    - expiryDate (VARCHAR(255)) NULL
    - feesAmount (VARCHAR(255)) NULL
    - forwardingInstitutionCode (VARCHAR(255)) NULL
    - mcc (VARCHAR(255)) NULL
    - mti (VARCHAR(255)) NULL
    - networkManagementCode (VARCHAR(255)) NULL
    - pan (VARCHAR(255)) NULL
    - pointOfServiceConditionCode (VARCHAR(255)) NULL
    - posDataCode (VARCHAR(255)) NULL
    - posEntryMode (VARCHAR(255)) NULL
    - processingCode (VARCHAR(255)) NULL
    - replacementAmount (VARCHAR(255)) NULL
    - responseCode (VARCHAR(255)) NULL
    - rrn (VARCHAR(255)) NULL
    - serviceConditionCode (VARCHAR(255)) NULL
    - settlementAmount (VARCHAR(255)) NULL
    - settlementConversionRate (VARCHAR(255)) NULL
    - settlementCurrencyCode (VARCHAR(255)) NULL
    - settlementDate (VARCHAR(255)) NULL
    - stan (VARCHAR(255)) NULL
    - timeLocalTransaction (VARCHAR(255)) NULL
    - transactionAmount (VARCHAR(255)) NULL
    - transactionCurrencyCode (VARCHAR(255)) NULL
    - transactionId (VARCHAR(255)) NULL
    - updated (INTEGER) NULL
    - kitNo (VARCHAR(255)) NULL
    - description (VARCHAR(255)) NULL
    - originalDataElement (VARCHAR(50)) NULL
    - authorizedAmount (VARCHAR(100)) NULL
    - encryptedHexCardNo (VARCHAR(100)) NULL
    - panSerialNumber (VARCHAR(20)) NULL
    - isCOF (TINYINT) NULL
    - isRecurring (TINYINT) NULL
    - isInstallPayment (TINYINT) NULL
    - isPinPresent (TINYINT) NULL
    - isPreStored (TINYINT) NULL
    - isMoto (TINYINT) NULL
    - cvv2Present (TINYINT) NULL
    - preValidated (TINYINT) NULL
    - dcc (TINYINT) NULL
    - international (TINYINT) NULL
    - eciIndicator (VARCHAR(10)) NULL
    - isTokenized (TINYINT) NULL
    - ecomAcsTranId (VARCHAR(255)) NULL
    - isAccountVerification (TINYINT) NULL
    - isPreAuth (TINYINT) NULL
    - encryptedVfcCardNumber (VARCHAR(256)) NULL
    - vfcRuleId (VARCHAR(64)) NULL

## Table: wallet
  Table: wallet
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - balance (DOUBLE) NULL
    - is_negative (BIT) NULL
    - business_entity_fkey (BIGINT) NULL
    - product_fkey (BIGINT) NULL
    - wallet_type_fkey (BIGINT) NULL
    - lien_balance (DECIMAL(14, 4)) NULL
    - FOREIGN KEY (business_entity_fkey) REFERENCES business_entity(pkey)
    - FOREIGN KEY (wallet_type_fkey) REFERENCES channel(pkey)
    - FOREIGN KEY (product_fkey) REFERENCES product(pkey)

## Table: wallet_limit
  Table: wallet_limit
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - dailyCredit (DOUBLE) NULL
    - dailyDebit (DOUBLE) NULL
    - monthlyCredit (DOUBLE) NULL
    - monthlyDebit (DOUBLE) NULL
    - quarterlyCredit (DOUBLE) NULL
    - quarterlyDebit (DOUBLE) NULL
    - weeklyCredit (DOUBLE) NULL
    - weeklyDebit (DOUBLE) NULL
    - yearlyCredit (DOUBLE) NULL
    - yearlyDebit (DOUBLE) NULL
    - wallet_type (BIGINT) NULL
    - corporate (BIGINT) NULL
    - fallback (BIGINT) NULL
    - dailyCreditCount (INTEGER) NULL
    - dailyDebitCount (INTEGER) NULL
    - monthlyCreditCount (INTEGER) NULL
    - monthlyDebitCount (INTEGER) NULL
    - quarterlyCreditCount (INTEGER) NULL
    - quarterlyDebitCount (INTEGER) NULL
    - weeklyCreditCount (INTEGER) NULL
    - weeklyDebitCount (INTEGER) NULL
    - yearlyCreditCount (INTEGER) NULL
    - yearlyDebitCount (INTEGER) NULL
    - debitMaxAmount (DOUBLE) NULL
    - walletMaxAmount (DOUBLE) NULL
    - FOREIGN KEY (corporate) REFERENCES business_entity(pkey)
    - FOREIGN KEY (fallback) REFERENCES channel(pkey)
    - FOREIGN KEY (wallet_type) REFERENCES channel(pkey)

## Table: ysci_attempted_transaction
  Table: ysci_attempted_transaction
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - amount (VARCHAR(255)) NULL
    - apiName (VARCHAR(255)) NULL
    - description (VARCHAR(255)) NULL
    - kitNo (VARCHAR(255)) NULL
    - productCode (VARCHAR(255)) NULL
    - txnRefNo (VARCHAR(255)) NULL

## Table: ysci_auth_request
  Table: ysci_auth_request
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - MCC (VARCHAR(255)) NULL
    - amount (VARCHAR(255)) NULL
    - businessAppID (VARCHAR(255)) NULL
    - channel (VARCHAR(255)) NULL
    - curCode (VARCHAR(255)) NULL
    - institutionCode (VARCHAR(255)) NULL
    - merchantId (VARCHAR(255)) NULL
    - merchantName (VARCHAR(255)) NULL
    - network (VARCHAR(255)) NULL
    - productCode (VARCHAR(255)) NULL
    - proxyCardNo (VARCHAR(255)) NULL
    - requestStatus (INTEGER) NULL
    - retrievalRefNo (VARCHAR(255)) NULL
    - senderAccountNO (VARCHAR(255)) NULL
    - senderAddress (VARCHAR(255)) NULL
    - senderCity (VARCHAR(255)) NULL
    - senderContryCode (VARCHAR(255)) NULL
    - senderName (VARCHAR(255)) NULL
    - senderStateCode (VARCHAR(255)) NULL
    - sourceFundCode (VARCHAR(255)) NULL
    - systemTraceAuditNumber (VARCHAR(255)) NULL
    - terminalID (VARCHAR(255)) NULL
    - traceNo (VARCHAR(255)) NULL
    - transactionAmount (VARCHAR(255)) NULL
    - transactionCurrency (VARCHAR(255)) NULL
    - transactionType (VARCHAR(255)) NULL
    - trasactionCurrency (VARCHAR(255)) NULL
    - txnRefNo (VARCHAR(255)) NULL
    - authID (VARCHAR(255)) NULL
    - txnID (VARCHAR(255)) NULL
    - additionalInfo (VARCHAR(255)) NULL
    - additionalMessage (VARCHAR(255)) NULL
    - participationID (VARCHAR(255)) NULL
    - receiverAccountNo (VARCHAR(255)) NULL
    - receiverCity (VARCHAR(255)) NULL
    - receiverCountry (VARCHAR(255)) NULL
    - receiverCountryOfBirth (VARCHAR(255)) NULL
    - receiverDateOfBirth (VARCHAR(255)) NULL
    - receiverFirstName (VARCHAR(255)) NULL
    - receiverIDCountryCode (VARCHAR(255)) NULL
    - receiverIDExpiryDate (VARCHAR(255)) NULL
    - receiverIDNo (VARCHAR(255)) NULL
    - receiverIDType (VARCHAR(255)) NULL
    - receiverLastName (VARCHAR(255)) NULL
    - receiverMiddleName (VARCHAR(255)) NULL
    - receiverNationality (VARCHAR(255)) NULL
    - receiverPhoneNo (VARCHAR(255)) NULL
    - receiverPostalCode (VARCHAR(255)) NULL
    - receiverStateCode (VARCHAR(255)) NULL
    - receiverStreetAddress (VARCHAR(255)) NULL
    - senderCountry (VARCHAR(255)) NULL
    - senderCountryOfBirth (VARCHAR(255)) NULL
    - senderDateOfBirth (VARCHAR(255)) NULL
    - senderFirstName (VARCHAR(255)) NULL
    - senderID (VARCHAR(255)) NULL
    - senderIDCountryCode (VARCHAR(255)) NULL
    - senderIDExpiryDate (VARCHAR(255)) NULL
    - senderIDNo (VARCHAR(255)) NULL
    - senderIDType (VARCHAR(255)) NULL
    - senderLastName (VARCHAR(255)) NULL
    - senderMiddleName (VARCHAR(255)) NULL
    - senderNationality (VARCHAR(255)) NULL
    - senderPhoneNo (VARCHAR(255)) NULL
    - senderPostalCode (VARCHAR(255)) NULL
    - senderStreetAddress (VARCHAR(255)) NULL
    - txnPurpose (VARCHAR(255)) NULL
    - uniqueRefNo (VARCHAR(255)) NULL
    - uniqueTxnRef (VARCHAR(255)) NULL

## Table: ysci_imps_request
  Table: ysci_imps_request
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - benAccNo (VARCHAR(255)) NULL
    - benAccType (VARCHAR(255)) NULL
    - benIFSCCode (VARCHAR(255)) NULL
    - benName (VARCHAR(255)) NULL
    - channel (VARCHAR(255)) NULL
    - currency (VARCHAR(255)) NULL
    - productCode (VARCHAR(255)) NULL
    - refText1 (VARCHAR(255)) NULL
    - refText2 (VARCHAR(255)) NULL
    - refText3 (VARCHAR(255)) NULL
    - remAccNo (VARCHAR(255)) NULL
    - remMobileNo (VARCHAR(255)) NULL
    - remName (VARCHAR(255)) NULL
    - remProxyCardNo (VARCHAR(255)) NULL
    - remarks (VARCHAR(255)) NULL
    - status (INTEGER) NULL
    - transactionRefNumber (VARCHAR(255)) NULL
    - transferAmount (VARCHAR(255)) NULL
    - txnDateTime (VARCHAR(255)) NULL

## Table: ysci_reversal_request
  Table: ysci_reversal_request
    - pkey (BIGINT) NOT NULL
    - changed (DATETIME) NULL
    - changer (VARCHAR(255)) NULL
    - created (DATETIME) NULL
    - creator (VARCHAR(255)) NULL
    - deleted (BIT) NULL
    - version (BIGINT) NULL
    - MCC (VARCHAR(255)) NULL
    - amount (VARCHAR(255)) NULL
    - businessAppID (VARCHAR(255)) NULL
    - channel (VARCHAR(255)) NULL
    - curCode (VARCHAR(255)) NULL
    - institutionCode (VARCHAR(255)) NULL
    - merchantID (VARCHAR(255)) NULL
    - merchantName (VARCHAR(255)) NULL
    - network (VARCHAR(255)) NULL
    - productCode (VARCHAR(255)) NULL
    - productId (VARCHAR(255)) NULL
    - proxyCardNo (VARCHAR(255)) NULL
    - retrievalRefNo (VARCHAR(255)) NULL
    - senderAccountNo (VARCHAR(255)) NULL
    - senderName (VARCHAR(255)) NULL
    - senderRefNo (VARCHAR(255)) NULL
    - status (INTEGER) NULL
    - terminalID (VARCHAR(255)) NULL
    - traceNo (VARCHAR(255)) NULL
    - transactionAmount (VARCHAR(255)) NULL
    - transactionCurrency (VARCHAR(255)) NULL
    - transactionType (VARCHAR(255)) NULL
    - txnRefNo (VARCHAR(255)) NULL
    - authID (VARCHAR(255)) NULL
    - txnID (VARCHAR(255)) NULL
    - additionalInfo (VARCHAR(255)) NULL
    - additionalMessage (VARCHAR(255)) NULL
    - participationID (VARCHAR(255)) NULL
    - receiverAccountNo (VARCHAR(255)) NULL
    - receiverCity (VARCHAR(255)) NULL
    - receiverCountry (VARCHAR(255)) NULL
    - receiverCountryOfBirth (VARCHAR(255)) NULL
    - receiverDateOfBirth (VARCHAR(255)) NULL
    - receiverFirstName (VARCHAR(255)) NULL
    - receiverIDCountryCode (VARCHAR(255)) NULL
    - receiverIDExpiryDate (VARCHAR(255)) NULL
    - receiverIDNo (VARCHAR(255)) NULL
    - receiverIDType (VARCHAR(255)) NULL
    - receiverLastName (VARCHAR(255)) NULL
    - receiverMiddleName (VARCHAR(255)) NULL
    - receiverNationality (VARCHAR(255)) NULL
    - receiverPhoneNo (VARCHAR(255)) NULL
    - receiverPostalCode (VARCHAR(255)) NULL
    - receiverStateCode (VARCHAR(255)) NULL
    - receiverStreetAddress (VARCHAR(255)) NULL
    - senderAddress (VARCHAR(255)) NULL
    - senderCity (VARCHAR(255)) NULL
    - senderCountry (VARCHAR(255)) NULL
    - senderCountryOfBirth (VARCHAR(255)) NULL
    - senderDateOfBirth (VARCHAR(255)) NULL
    - senderFirstName (VARCHAR(255)) NULL
    - senderID (VARCHAR(255)) NULL
    - senderIDCountryCode (VARCHAR(255)) NULL
    - senderIDExpiryDate (VARCHAR(255)) NULL
    - senderIDNo (VARCHAR(255)) NULL
    - senderIDType (VARCHAR(255)) NULL
    - senderLastName (VARCHAR(255)) NULL
    - senderMiddleName (VARCHAR(255)) NULL
    - senderNationality (VARCHAR(255)) NULL
    - senderPhoneNo (VARCHAR(255)) NULL
    - senderPostalCode (VARCHAR(255)) NULL
    - senderStateCode (VARCHAR(255)) NULL
    - senderStreetAddress (VARCHAR(255)) NULL
    - sourceFundCode (VARCHAR(255)) NULL
    - txnPurpose (VARCHAR(255)) NULL
    - uniqueRefNo (VARCHAR(255)) NULL
    - uniqueTxnRef (VARCHAR(255)) NULL


### ER Diagram
```mermaid
erDiagram
    Bill_Payment_Req {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 amount
        VARCHAR_255 auth_1
        VARCHAR_255 auth_2
        VARCHAR_255 auth_3
        VARCHAR_255 biller_id
        VARCHAR_255 business_entity_id
        VARCHAR_255 business_id
        VARCHAR_255 date_time
        VARCHAR_255 description
        VARCHAR_255 from_entity_id
        VARCHAR_255 product_id
        VARCHAR_255 to_entity_id
        VARCHAR_255 txn_id
        VARCHAR_255 txn_origin
        VARCHAR_255 txn_type
        INTEGER yapcode
    }
    Bill_Payment_Res {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 checksum
        VARCHAR_255 customer_id
        VARCHAR_255 error_code
        VARCHAR_255 error_message
        VARCHAR_255 filler_1
        VARCHAR_255 filler_2
        VARCHAR_255 filler_3
        VARCHAR_255 message_id
        VARCHAR_255 payment_status
        VARCHAR_255 reason
        VARCHAR_255 source_id
        VARCHAR_255 status
        VARCHAR_255 status_code
        VARCHAR_255 date_time
        VARCHAR_255 trace_id
        VARCHAR_255 txn_id
        VARCHAR_255 user_id
        VARCHAR_255 valid
    }
    CreateLoanPendingReq_transactions {
        BIGINT pkey
        BIGINT CreateLoanPendingReq_pkey
        DOUBLE amount
        VARCHAR_255 extTxnId
    }
    Jri_Auth {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 auth_key
        VARCHAR_255 corporate_id
        VARCHAR_255 email_id
        VARCHAR_255 password
        VARCHAR_255 security_key
        VARCHAR_255 status
    }
    Jri_Prepaid_Req {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 Amount
        VARCHAR_255 Business_Entity_Id
        VARCHAR_255 Comment
        VARCHAR_255 From_Entity_Id
        VARCHAR_255 Is_PostPaid
        BIT Is_Special
        VARCHAR_255 Mobile
        VARCHAR_255 Product_Id
        VARCHAR_255 Provider
        VARCHAR_255 Service_Type
        VARCHAR_255 Ref_No
        VARCHAR_255 To_Entity_Id
        VARCHAR_255 transactionOrigin
        VARCHAR_255 transactionType
    }
    Jri_Prepaid_Res {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 Amount
        VARCHAR_255 Is_Post_Paid
        VARCHAR_255 Mobile_No
        VARCHAR_255 Provider
        VARCHAR_255 Service_Type
        VARCHAR_255 Status
        VARCHAR_255 Ref_No
        VARCHAR_255 transactionReference
    }
    PG_Reversal_Batch {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 inputData
        VARCHAR_255 responseData
        BIT success
    }
    PaymentIdRequest {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DOUBLE amount
        VARCHAR_255 entity_id
        VARCHAR_255 payment_req_id
        INTEGER pgProvider
    }
    Pg_Response {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 accountID
        VARCHAR_255 amount
        VARCHAR_255 billingAddress
        VARCHAR_255 billingCity
        VARCHAR_255 billingCountry
        VARCHAR_255 billingEmail
        VARCHAR_255 billingName
        VARCHAR_255 billingPhone
        VARCHAR_255 billingPostalCode
        VARCHAR_255 billingState
        VARCHAR_255 dateCreated
        VARCHAR_255 deliveryAddress
        VARCHAR_255 deliveryCity
        VARCHAR_255 deliveryCountry
        VARCHAR_255 deliveryName
        VARCHAR_255 deliveryPhone
        VARCHAR_255 deliveryPostalCode
        VARCHAR_255 deliveryState
        VARCHAR_255 description
        VARCHAR_255 isFlagged
        VARCHAR_255 merchantRefNo
        VARCHAR_255 mode
        VARCHAR_255 paymentID
        VARCHAR_255 paymentMethod
        VARCHAR_255 paymentMode
        VARCHAR_255 paymentStatus
        VARCHAR_255 requestID
        VARCHAR_255 responseCode
        VARCHAR_255 responseMessage
        VARCHAR_255 secureHash
        VARCHAR_255 transactionID
    }
    REVINFO {
        INTEGER REV
        BIGINT REVTSTMP
    }
    RechargeTxn_Response {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 Api_Name
        VARCHAR_255 Auth_Code
        VARCHAR_255 Entity_Id
        VARCHAR_255 Error_Code
        VARCHAR_255 Error_Msg
        VARCHAR_255 User_Number
        VARCHAR_255 Result_Code
        VARCHAR_255 Session_Id
        VARCHAR_255 To_Entity_Id
        VARCHAR_255 Txn_Date
        VARCHAR_255 Trans_Id
        VARCHAR_255 Txn_Status
        BIGINT Recharge_Req_fkey
        VARCHAR_255 bill_date
        VARCHAR_255 bill_due_date
        VARCHAR_255 bill_number
        VARCHAR_255 customer_name
        VARCHAR_255 outstating_bill_amount
        VARCHAR_255 partial_allowed
        VARCHAR_255 outstatnding_bill_amount
    }
    Recharge_Req {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DOUBLE Amount
        VARCHAR_255 Business
        VARCHAR_255 Business_Entity_Id
        VARCHAR_255 Comment
        VARCHAR_255 External_Txn_Id
        VARCHAR_255 From_Entity_Id
        VARCHAR_255 User_Number
        INTEGER Operator_Code
        VARCHAR_255 Product_Id
        VARCHAR_255 To_Entity_Id
        BIT Special
        VARCHAR_255 session_id
    }
    Recharge_Req_RechargeTxn_Response {
        BIGINT pkey
        BIGINT Recharge_Req_pkey
        BIGINT rechargeTxnResponseList_pkey
    }
    Recharge_Reversal_Batch {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_2550 inputData
        VARCHAR_2550 responseData
        BIT success
    }
    TagThreshold {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_20 tag_class
        DOUBLE min_balance
        BIGINT branch_fk
    }
    account_closure_trail {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        BIGINT sclcr_fkey
        VARCHAR_255 account_no
        DOUBLE maturity_amount
        VARCHAR_255 execution_step
        INTEGER retry_count
        DOUBLE enquiry_amount
        VARCHAR_255 message
    }
    account_details {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 accountCurrency
        TEXT accountNo
        INTEGER accountStatus
        INTEGER accountType
        VARCHAR_255 bankId
        VARCHAR_255 branchId
        BIT defaultAccount
        VARCHAR_255 entityId
        VARCHAR_255 ifscCode
        DOUBLE amount
        VARCHAR_255 schemeCode
        VARCHAR_255 kitNo
        VARCHAR_255 paymentRef
        VARCHAR_255 fundingAccountNo
        VARCHAR_255 modeOfCreation
        TINYINT isRetryAble
        INTEGER paymentCategory
        VARCHAR_512 hashAccountNo
    }
    account_provider {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 description
        VARCHAR_255 name
        LONGBLOB publicKey
        INTEGER status
    }
    address {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 city
        VARCHAR_255 country
        VARCHAR_255 county
        VARCHAR_255 state
        VARCHAR_255 zip_code
    }
    address_customer {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        MEDIUMTEXT address1
        MEDIUMTEXT address2
        MEDIUMTEXT address3
        MEDIUMTEXT address4
        MEDIUMTEXT city
        MEDIUMTEXT country
        MEDIUMTEXT pinCode
        MEDIUMTEXT state
        VARCHAR_255 title
        BIGINT customer_fkey
        INTEGER addressType
        VARCHAR_512 hashAddress1
        VARCHAR_512 hashAddress2
        VARCHAR_512 hashAddress3
        VARCHAR_512 hashAddress4
        VARCHAR_512 hashCity
        VARCHAR_512 hashState
        VARCHAR_512 hashCountry
        VARCHAR_512 hashPinCode
    }
    address_verification_results {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 postal_code
        VARCHAR_255 street
    }
    amount_load {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DOUBLE amount
        VARCHAR_255 business
        VARCHAR_255 businessId
        VARCHAR_255 description
        VARCHAR_255 fromEntityId
        DATETIME loadDate
        VARCHAR_255 productId
        BIGINT transactionId
        VARCHAR_255 desctiption
        DATETIME load_date
        INTEGER load_status
        BIGINT kit_fkey
        BIGINT from_wallet_fkey
        BIGINT product_fkey
        VARCHAR_255 fromName
        VARCHAR_255 corporate_name
        VARCHAR_255 verification_no
    }
    amount_stage_debit {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DOUBLE totalAmount
        DOUBLE amountToBeDebited
        VARCHAR_1 debitStatus
        INTEGER debitPriority
        VARCHAR_255 business
        VARCHAR_255 description
        VARCHAR_255 external_txn_id
        VARCHAR_255 fromEntityId
        VARCHAR_255 fromProductId
        VARCHAR_255 toBusiness
        VARCHAR_255 toEntityId
        VARCHAR_255 toProductId
        VARCHAR_255 transactionType
        DATETIME debitDate
        VARCHAR_500 transactionId
        VARCHAR_255 corporate_name
        VARCHAR_255 verification_no
        VARCHAR_25 rrn
        VARCHAR_25 authCode
        VARCHAR_25 kitNo
    }
    api_credentials {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 user_email
        VARCHAR_255 password
        VARCHAR_255 provider
        VARCHAR_255 organization
        VARCHAR_255 secretKey
        BIGINT expirationMillis
    }
    api_version {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 app_name
        VARCHAR_255 base_url
        BIGINT current_version
        VARCHAR_255 db_version
        BIGINT min_req_version
        VARCHAR_255 update_text
    }
    apportionment_history {
        BIGINT pkey
        DOUBLE amount
        DATETIME created
        BIGINT credit_txn
        BIGINT debit_txn
        DATETIME knockOffDate
        DATETIME changed
        VARCHAR_255 changer
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        BIGINT customer_fkey
        DOUBLE overLimitAmount
    }
    asset_revolver_classification {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        INTEGER from_dpd
        INTEGER to_dpd
        VARCHAR_50 internal_asset_type
        VARCHAR_50 external_asset_type
        VARCHAR_20 type
        BIGINT revolver
        INTEGER internal_asset_rank
        INTEGER external_asset_rank
    }
    asset_type_logs {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        BIGINT customer_fkey
        VARCHAR_255 old_asset_type_internal
        VARCHAR_255 new_asset_type_internal
        VARCHAR_255 old_asset_type_external
        VARCHAR_255 new_asset_type_external
        DATETIME old_dpd_updated_date
        DATETIME new_dpd_updated_date
    }
    auth_initiate_reponse {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 Url_Id
        VARCHAR_255 auth_status
        VARCHAR_255 cardholder_id
        VARCHAR_255 errorcode
        VARCHAR_255 issuer_guid
        VARCHAR_255 otp
        INTEGER status
        VARCHAR_255 unique_value
        BIGINT request_fkey
    }
    auth_initiate_request {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 card_exp_date
        VARCHAR_255 card_holder_status
        VARCHAR_255 card_no
        VARCHAR_255 cvd2
        VARCHAR_255 language_code
        VARCHAR_255 otp
        VARCHAR_255 tenant
        VARCHAR_255 tran_id
        VARCHAR_255 error_code
    }
    auto_sweepin_config {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        TINYINT deleted
        BIGINT version
        BIGINT business_fkey
        TINYINT sweepin_enabled
        INTEGER sweepin_priority
        DOUBLE sweepin_threshold
        DOUBLE max_sweepin_amount
    }
    bank_customer {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 entity_id
        VARCHAR_255 tenant_name
        TEXT first_name
        TEXT last_name
        TEXT date_of_birth
        VARCHAR_512 email_address
        VARCHAR_512 hash_email_address
        VARCHAR_512 mobile_number
        VARCHAR_512 hash_mobile_number
        VARCHAR_512 cif
        VARCHAR_512 hash_cif
        VARCHAR_512 national_id
        VARCHAR_512 hash_national_id
        BIGINT kit
        VARCHAR_255 kit_no
        VARCHAR_255 card_no
        INTEGER kit_status
        BIT is_secondary
        VARCHAR_255 bin
        VARCHAR_30 network_type
    }
    beneficiary_details {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        INTEGER accountType
        DATETIME activatedDate
        VARCHAR_255 beneficiaryAccountNo
        VARCHAR_255 beneficiaryId
        VARCHAR_255 beneficiaryName
        VARCHAR_255 beneficiaryType
        VARCHAR_255 cardNo
        VARCHAR_255 description
        VARCHAR_255 entityId
        VARCHAR_255 ifsc
        VARCHAR_255 nickName
        VARCHAR_255 status
        VARCHAR_255 transactionAllowed
        VARCHAR_255 beneficiaryBankName
        VARCHAR_255 beneficiaryEmail
        VARCHAR_255 beneficiaryMobile
        VARCHAR_100 beneficiaryAddress1
        VARCHAR_100 beneficiaryAddress2
    }
    billdesk_pg_response {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 additional_info1
        VARCHAR_255 additional_info2
        VARCHAR_255 additional_info3
        VARCHAR_255 additional_info4
        VARCHAR_255 additional_info5
        VARCHAR_255 additional_info6
        VARCHAR_255 additional_info7
        VARCHAR_255 auth_status
        VARCHAR_255 bank_id
        VARCHAR_255 bank_merchant_id
        VARCHAR_255 bank_reference_no
        VARCHAR_255 check_sum
        VARCHAR_255 currency_name
        VARCHAR_255 customer_id
        VARCHAR_255 error_description
        VARCHAR_255 error_status
        VARCHAR_255 item_code
        VARCHAR_255 merchant_id
        VARCHAR_255 security_id
        VARCHAR_255 security_password
        VARCHAR_255 security_type
        VARCHAR_255 settlement_type
        VARCHAR_255 txn_amount
        VARCHAR_255 txn_date
        VARCHAR_255 txn_reference_no
        VARCHAR_255 txn_type
        VARCHAR_255 refund_status
    }
    bin {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 bankName
        VARCHAR_255 bin
        INTEGER binType
        VARCHAR_255 customer
        VARCHAR_255 m2p
        VARCHAR_255 merchant
        INTEGER networkType
        VARCHAR_255 onUsMapping
        INTEGER priority
    }
    bin_group {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 bankName
        VARCHAR_255 bin
        INTEGER binType
        INTEGER network_type
        INTEGER priority
        VARCHAR_255 customer_mapping
        VARCHAR_255 m2p_mapping
        VARCHAR_255 merchant_mapping
        VARCHAR_255 on_us_mapping
        BIGINT product_fkey
        BIGINT security_fkey
        BIGINT emvCardType_pkey
        VARCHAR_50 provider
        VARCHAR_50 parentBank
    }
    bin_grouping {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 bin
        DOUBLE fees
        VARCHAR_255 product_id
    }
    block_code_config {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        INTEGER block_code
        BIT card_control_enabled
        BIT issuance_enabled
        BIT statement_enabled
        TEXT txn_types_enabled
        VARCHAR_255 blocked_reports
        VARCHAR_255 single_use_reports
        BIT isReversible
        TINYINT frm_call_required
    }
    block_code_customer_mapping {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        INTEGER block_code
        VARCHAR_255 block_reason
        BIGINT customer_fkey
        INTEGER block_inducer
    }
    branch {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 branch_code
        VARCHAR_255 branch_email
        VARCHAR_255 branch_mobile
        VARCHAR_255 branch_name
        VARCHAR_255 branch_phone
        VARCHAR_255 ifsc_code
    }
    bucket_config_override {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DOUBLE interestRate
        DOUBLE minDuePercentage
        INTEGER type
        VARCHAR_255 value
        BIGINT bucket
        BIT isActive
    }
    bucket_customer_mapping {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DOUBLE amount
        BIGINT customer_fkey
        DOUBLE interest_charged
        DOUBLE interest_waived
        DATETIME interest_calculated_date
        DATETIME last_statement_generation_date
        DECIMAL_12__2 limit_utilization
        BIGINT bucket
    }
    bucket_customer_mapping_AUD {
        BIGINT pkey
        INTEGER REV
        TINYINT REVTYPE
        DOUBLE amount
        BIGINT customer_fkey
        DOUBLE interest_charged
        DOUBLE interest_waived
        DATETIME interest_calculated_date
        DATETIME last_statement_generation_date
        DECIMAL_12__2 limit_utilization
        BIGINT bucket
    }
    buckets {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 bucket
        INTEGER bucket_level
        VARCHAR_255 business
        BIT cashback_absolute
        INTEGER cashback_value
        INTEGER credit_free_period
        DATETIME next_statement_date
        DOUBLE fees
        BIT fees_absolute
        DOUBLE interest_rate
        BIT interest_till_paid
        BIT is_sub_limit_bucket
        DOUBLE limit_utilization
        DOUBLE max_fees
        DOUBLE min_due_percentage
        DOUBLE min_fees
        DOUBLE point_for_amount
        INTEGER revolver_bucket_level
        DATETIME valid_from
        DATETIME valid_to
        BIGINT card_type
        BIGINT cardType
        BIT is_rewards_applicable
        VARCHAR_255 bucket_transaction_category
        INTEGER write_off_bucket_level
        VARCHAR_255 bucket_category
    }
    buckets_AUD {
        BIGINT pkey
        INTEGER REV
        TINYINT REVTYPE
        VARCHAR_255 bucket
        INTEGER bucket_level
        BIT cashback_absolute
        INTEGER cashback_value
        INTEGER credit_free_period
        DATETIME next_statement_date
        DECIMAL_12__2 fees
        DECIMAL_12__2 interest_rate
        BIT interest_till_paid
        DECIMAL_12__2 min_due_percentage
        DECIMAL_12__2 point_for_amount
        DATETIME valid_from
        DATETIME valid_to
        BIGINT card_type
        INTEGER revolver_bucket_level
    }
    business_account {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        BIGINT account_provider
        BIGINT business_fkey
        VARCHAR_255 inboundAccountNo
        VARCHAR_255 outboundAccountNo
    }
    business_account_business_account_detail {
        BIGINT pkey
        BIGINT business_account_pkey
        BIGINT accountDetails_pkey
    }
    business_account_detail {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 keyDetail
        VARCHAR_255 valueDetail
    }
    business_custom_field {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 fieldName
        VARCHAR_500 fieldValue
        BIGINT business_fkey
        VARCHAR_50 description
    }
    business_document {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 expiry_date
        VARCHAR_255 id_number
        VARCHAR_255 file_path
        VARCHAR_255 id_type
        BIGINT business_entity_fkey
    }
    business_entity {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        MEDIUMTEXT address
        MEDIUMTEXT address2
        VARCHAR_255 app_guid
        VARCHAR_255 auth_code
        MEDIUMTEXT city
        VARCHAR_255 connectionUrl
        MEDIUMTEXT contact_no
        VARCHAR_255 fax_no
        VARCHAR_255 work_phone_no
        MEDIUMTEXT country
        VARCHAR_255 countryOfIssue
        VARCHAR_255 description
        MEDIUMTEXT emailAddress
        VARCHAR_255 entity_id
        INTEGER entity_type
        VARCHAR_255 firstName
        INTEGER gender
        BIT hasCustomer
        MEDIUMTEXT idNumber
        VARCHAR_255 idType
        BIT isBlocked
        BIT dependent
        VARCHAR_255 lastName
        INTEGER pincode
        VARCHAR_255 privateKey
        LONGBLOB publicKey
        DATETIME special_date
        VARCHAR_255 nationality
        VARCHAR_255 origination_system
        MEDIUMTEXT state
        INTEGER status
        VARCHAR_255 title
        INTEGER yapcode
        BIGINT kit
        BIGINT parent_fkey
        BIGINT product_fkey
        VARCHAR_255 enc_yapcode
        BIGINT branch
        VARCHAR_255 sor_entity_id
        VARCHAR_255 customerSegment
        VARCHAR_255 shortName
        VARCHAR_255 middleName
        MEDIUMTEXT hashEmailAddress
        VARCHAR_512 hashIdNumber
        VARCHAR_512 hashContactNo
        VARCHAR_512 hashAddress2
        VARCHAR_512 hashAddress
        VARCHAR_512 hashCity
        VARCHAR_512 hashCountry
        VARCHAR_512 hashState
        VARCHAR_255 custom_field1
        VARCHAR_255 custom_field2
        VARCHAR_255 custom_field3
        VARCHAR_255 custom_field4
        VARCHAR_255 custom_field5
        VARCHAR_255 DOB
        BIGINT customer
    }
    business_entity_mapping {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 businessId
        VARCHAR_255 corporate
        VARCHAR_255 entityId
        VARCHAR_255 tenant
    }
    business_flow {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        INTEGER flow
        INTEGER flowType
        BIGINT businessEntity
    }
    business_kit_mapping {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 businessId
        BIGINT merchant_fkey
    }
    card_acceptor {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 idCode
        VARCHAR_255 name
        VARCHAR_255 terminalId
        BIGINT address_fkey
    }
    card_art_details {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 alias_name
        VARCHAR_255 fourth_line
        VARCHAR_255 card_art_no
        BIGINT kit_fkey
    }
    card_request {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 address1
        VARCHAR_255 address2
        VARCHAR_255 city
        VARCHAR_255 country
        VARCHAR_255 email_address
        VARCHAR_255 otp
        VARCHAR_255 pin_code
        VARCHAR_255 state
        INTEGER status
        BIGINT customer_fkey
    }
    card_status_response {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        INTEGER cardStatus
        VARCHAR_255 npciResponseCode
    }
    card_type {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        INTEGER allowedDaysAfterDueDayForEntireStmtLoan
        DOUBLE annual_rate
        BIT block_limit_emi_interest
        VARCHAR_255 card_category
        INTEGER card_category_level
        DOUBLE card_closure_fee
        VARCHAR_255 card_currency_code
        DOUBLE card_fee
        DOUBLE cash_limit
        TEXT default_stmt_dates
        VARCHAR_255 disallowed_txn_types_entire_loan
        VARCHAR_255 forex_markup
        INTEGER free_physical_statement
        BIT include_overLimit_for_minDue_calculation
        BIT instant_late_fee
        VARCHAR_255 late_payment_fee
        INTEGER max_allowed_loan
        INTEGER maxRevolverLvlAllowedForEntireStmtLoan
        INTEGER max_tenure_emi
        DOUBLE membership_fee
        VARCHAR_255 membership_renewal
        DOUBLE membership_waiver_amount
        VARCHAR_255 membership_waiver_period
        DOUBLE min_amount_emi
        INTEGER min_days_emi_conversion
        INTEGER min_tenure_emi
        DOUBLE monthly_rate
        INTEGER no_of_bt
        INTEGER cash_knock_off
        INTEGER longue_space
        VARCHAR_255 over_limit_fee
        DOUBLE overLimit_minDue_percentage
        DOUBLE physical_statement_fee
        DOUBLE txn_limit
        INTEGER closure_txn_last_n_days
        BIT allowBilledTxnForEmi
        BIT allowPartialKnockOffTxnForEmi
        VARCHAR_255 fixed_due_days
        VARCHAR_255 due_days_from_statement
        VARCHAR_255 bounce_fee
        VARCHAR_255 physical_card_fee
        VARCHAR_255 bank_pool_account_no
        BIT is_rewards_enabled
        BIT bucket_based_repayment_push_to_rewards
        BIT free_first_card_issuance
        INTEGER expiry_in_months
        TEXT sub_txn_types_to_exclude_over_limit
        VARCHAR_255 joining_fee_config
        VARCHAR_255 upi_org_id
        VARCHAR_255 exclude_card_replace_fee_reason_codes
        VARCHAR_255 card_rush_delivery_fee
        VARCHAR_255 card_bulk_delivery_fee
        VARCHAR_255 card_normal_delivery_fee
        VARCHAR_255 tad_fee
        BIT insurance_premium_flag
        VARCHAR_255 insurance_premium_fee
        INTEGER closure_dpd
        INTEGER closure_remainder_start_dpd
        VARCHAR_255 supplementary_card_fee
        INTEGER max_free_supplementary_card
        VARCHAR_10 billing_model
        DOUBLE ignore_repayment_percentage
        INTEGER margin_days_due_date
        DOUBLE ignore_repayment_amount
        INTEGER dpd_margin_days
        VARCHAR_255 annual_fee_for_supplementary_card
        BIT kit_activation_required
        VARCHAR_50 security_type
        DOUBLE max_utilization_percentage
        VARCHAR_50 documents_enabled
        BIT security_deposit_os_ver_for_NPA
        BIT default_card_renewal_config
        VARCHAR_700 spend_sub_txn_types
        VARCHAR_255 interest_day_count_method
    }
    card_verification_request {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 acquirerCountryCode
        VARCHAR_255 acquiringBin
        VARCHAR_255 retrievalReferenceNumber
        VARCHAR_255 systemsTraceAuditNumber
        VARCHAR_255 cvv2
        VARCHAR_255 expiry
        VARCHAR_255 acc_no
        BIGINT address_verification_results_fkey
        BIGINT card_acceptor_fkey
    }
    cardtype_sublimit_mapping {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DOUBLE allowed_limit
        VARCHAR_255 subLimitType
        BIGINT card_type
    }
    channel {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        BIT atm
        INTEGER authorization
        INTEGER cardType
        VARCHAR_255 channel
        VARCHAR_255 description
        BIT kyc
        INTEGER priority
        VARCHAR_255 providerId
        BIT registration
        BIGINT product_pkey
        DOUBLE maxBalance
        DOUBLE minBalance
    }
    closure_inducer_config {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_100 inducer
        VARCHAR_255 closure_config
        VARCHAR_255 workflow_pause_step
    }
    communication {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 contact_no
        BIGINT customer_fkey
        VARCHAR_255 email_id
        BIT notification
    }
    company_info {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        INTEGER comapany_category
        VARCHAR_255 company_name
    }
    corporate_Details {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 authority
        VARCHAR_255 borrowerShortName
        VARCHAR_255 borrowersLegalConstitiution
        VARCHAR_255 borrowersName
        VARCHAR_255 businessCategory
        VARCHAR_255 classOfActivity1
        VARCHAR_255 classOfActivity2
        VARCHAR_255 classOfActivity3
        VARCHAR_255 companyIdentificationNumber
        VARCHAR_255 creditRating
        VARCHAR_255 creditRatingExpiryDate
        VARCHAR_255 creditRatingIssueDate
        VARCHAR_255 creditRatingProvider
        VARCHAR_255 crn
        VARCHAR_255 doi
        VARCHAR_255 duns
        VARCHAR_255 entityId
        VARCHAR_255 financialYear
        VARCHAR_255 industryType
        VARCHAR_255 mid
        VARCHAR_255 numberOfEmployee
        VARCHAR_255 officeTelephoneNo
        VARCHAR_255 officeTeleponeNoArea
        VARCHAR_255 salesFigure
        VARCHAR_255 serviceTax
        VARCHAR_255 sicCode
        VARCHAR_255 tin
        VARCHAR_255 gstNumber
    }
    corporate_channel {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        INTEGER priority
        BIT registration
        BIGINT channel_pkey
        BIGINT corporate_fkey
    }
    corporate_cust_mapping {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 entityId
        VARCHAR_255 tenant
        BIGINT corporate_fkey
    }
    corporate_custom_fields {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 domain_key
        INTEGER domain_type
        VARCHAR_255 field
        VARCHAR_255 value
    }
    corporate_rule {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        BIT allow
        VARCHAR_255 bin
        VARCHAR_255 from_format
        BIT is_child
        VARCHAR_255 set_field
        VARCHAR_255 set_type
        VARCHAR_255 set_value
        VARCHAR_255 to_format
        INTEGER restriction_type
        BIGINT child_rule
        BIGINT mastercard_field
        BIGINT rulegrouping_fkey
        BIGINT rupay_field
        BIGINT visa_field
    }
    corporate_transaction {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 amount
        VARCHAR_255 balance
        VARCHAR_255 corporate
        VARCHAR_255 description
        VARCHAR_255 tx_ref
        VARCHAR_255 txn_type
        INTEGER networkType
        VARCHAR_100 ext_txn_id
        VARCHAR_20 tenant
        VARCHAR_20 rrn
        VARCHAR_20 kit_no
        VARCHAR_255 network_id
        INTEGER txn_network
    }
    create_loan_pending_requests {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        BIT bnpl
        VARCHAR_255 entityId
        DOUBLE loanAmount
        VARCHAR_255 loanId
        VARCHAR_255 extTxnId
        INTEGER status
        DOUBLE advEmiAmount
        INTEGER tenure
        INTEGER retryCount
        DATETIME next_installment_date
    }
    create_transaction_reqest {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DOUBLE amount
        VARCHAR_255 businessEntityId
        VARCHAR_255 businessId
        VARCHAR_255 businessType
        VARCHAR_255 channel
        VARCHAR_255 description
        VARCHAR_255 externalTransactionId
        DOUBLE fromBalance
        VARCHAR_255 fromBusinessId
        VARCHAR_255 fromEntityId
        VARCHAR_255 fromName
        VARCHAR_255 fromProductId
        VARCHAR_255 mcc
        VARCHAR_255 merchantData
        VARCHAR_255 productId
        INTEGER stageType
        DOUBLE toBalance
        VARCHAR_255 toBusinessId
        VARCHAR_255 toEntityId
        VARCHAR_255 toName
        VARCHAR_255 transactionOrigin
        VARCHAR_255 transactionType
        INTEGER txnStatus
    }
    credit_bureau_data {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DOUBLE avg_credit_card_payment
        INTEGER credit_score
        VARCHAR_255 entity_id
        INTEGER no_of_credit_cards
        INTEGER no_of_inquiries
        INTEGER no_of_loans
        VARCHAR_255 pan
    }
    credit_fee_configuration {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        BIT absolute
        VARCHAR_255 fee_rule_name
        VARCHAR_255 fee_type
        DOUBLE fees
        DOUBLE max_amount
        DOUBLE max_fees
        DOUBLE min_amount
        DOUBLE min_fees
        INTEGER from_dpd
        INTEGER to_dpd
    }
    credit_fee_transaction {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DOUBLE amount
        BIGINT transaction_bucket
        BIGINT customer_fkey
        VARCHAR_255 ext_transaction_id
        VARCHAR_255 sub_txn_type
        DATETIME transaction_date
        VARCHAR_255 txn_description
        VARCHAR_255 txn_type
        BIGINT statement_mapping
    }
    credit_induced_failed_txn {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DOUBLE amount
        VARCHAR_255 description
        VARCHAR_255 entityId
        VARCHAR_255 extTxnId
        INTEGER failedTxnType
        VARCHAR_255 lastErrorMessage
        INTEGER retryCount
        INTEGER status
        INTEGER transactionType
        DATETIME txnCreated
        VARCHAR_255 txnId
        INTEGER txnOrigin
        INTEGER loanRepaymentTxnType
        TEXT payload
        BIT lienMarkAmount
        BIGINT dependentPkey
        VARCHAR_15 lastErrorCode
    }
    credit_line_closure_request {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 entity_id
        VARCHAR_255 reason
        TINYINT os_validation
        VARCHAR_20 status
        VARCHAR_255 message
        VARCHAR_100 inducer
        VARCHAR_255 request_flow
        VARCHAR_20 current_status
        LONGBLOB metadata
        VARCHAR_255 workflow_pause_step
    }
    credit_processed_file {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 file_name
        VARCHAR_255 last_state
        INTEGER lines_processed
    }
    credit_product_config {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 fieldName
        TEXT_COLLATE__utf8mb4_unicode_ci_ fieldValue
        BIGINT customerFkey
    }
    credit_rule {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 billing_cycle
        DOUBLE business_cash_limit
        DOUBLE business_limit
        BIT charge_instant_over_limit_fee
        BIT charge_over_limit_fee_by_sub_limit
        BIT charge_single_over_sub_limit
        BIT check_total_sublimit_with_overall_limit
        INTEGER closure_txn_last_n_days
        INTEGER dpd_margin_days
        VARCHAR_255 fixed_due_date
        INTEGER days_from_statement
        BIGINT entity_fkey
        BIT external_fee_charge
        DOUBLE ignore_repayment_amount
        INTEGER margin_days_due_date
        DOUBLE minimum_min_due
        INTEGER monthly_statements
        DOUBLE marigin_allowed
        BIT rewards_push_realtime
        VARCHAR_255 rp_business
        VARCHAR_255 rp_corporate
        BIT secured
        DOUBLE service_tax
        VARCHAR_255 statement_date
        INTEGER statement_days
        VARCHAR_255 statement_process_days
        VARCHAR_255 statement_template
        VARCHAR_255 template_location
        VARCHAR_255 transaction_version
        INTEGER closure_notified_days
        INTEGER remainder_days
        BIT reverse_interest_refund
        INTEGER remainder_sent_days
        BIT prePaidPreCloseLoan
        BIT prePaidCancelLoan
        BIT enablePartEmiCancellation
        BIT enableEmiCancellation
        INTEGER billing_cycle_type
        INTEGER billing_cycle_interval
        BIT charge_revolver_interest_tax
        BIT charge_late_fee_daily
        INTEGER revolver_interval
        INTEGER payment_reminder_days_period
        BIT prePaidEntireOutstandingToSplitLoan
        BIT enable_accounting
        BIT enable_emi_conversion
        INTEGER activation_monitor_after_days
        INTEGER remainder_days_for_account_closure
        INTEGER payment_reminder_days_period_after_due_date
        BIT writeOffAndSettlement_notification_enabled
        BIT fd_dilution_on_outstanding
        BIT allow_extension_for_expired_entity
        VARCHAR_45 service_tax_type
        INTEGER npa_days
        INTEGER default_decimal_place
        INTEGER excess_payment_handling_type
        DOUBLE refund_threshold_for_consent_absolute
        DOUBLE refund_threshold_for_consent_percentage
        INTEGER refund_consent_expiry_days
        INTEGER action_post_expiry
        INTEGER rollback_dpd_mode
        BIT tax_reversible_on_fee_reversal
        VARCHAR_255 billingModel
        DOUBLE ignoreRepaymentpercentage
        BIT allow_knock_off_mad_balance_on_refunds
        BIT knock_off_mad_balance
        VARCHAR_255 renewal_card_status
        VARCHAR_255 renewal_expiry_card_notification
        INTEGER renewal_dpd_check_flag
        INTEGER renewal_dpd_check_history_count
        INTEGER renewal_dpd_margin_days_flag
        INTEGER renewal_kit_allocation_date
        BIT renewal_kit_allocation_flag
        VARCHAR_55 credit_product_category
        VARCHAR_55 statement_billing_frequency
        INTEGER dpd_days_technical_write_off
        VARCHAR_20 fee_and_tax_reversal_type
        INTEGER non_usage_account_closure_counter
        BIT npa_external_asset_auto_upgrade
        VARCHAR_255 technical_write_off_dates
        BIT npa_rollback
        BIT npa_dpd_rollback
        BIT npa_internal_asset_rollback
        BIT set_npa_date_inclusive_of_due_date
    }
    credit_rule_configuration {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 acquirer
        VARCHAR_255 country
        VARCHAR_255 currency
        VARCHAR_255 mcc
        VARCHAR_255 merchant
        VARCHAR_255 rule_name
        VARCHAR_255 terminal
        LONGTEXT txn
        VARCHAR_255 txn_origin
        LONGTEXT sub_txn_type
        BIT inclusive
        TEXT rule_expression
        DATETIME transaction_from_date
        DATETIME transaction_to_date
    }
    cron_logs {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 jobName
        INTEGER jobOrder
        TEXT_COLLATE__utf8mb4_unicode_ci_ message
        DATE forDate
        BIT jobStatus
    }
    cron_logs_config {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 jobName
        INTEGER jobOrder
        INTEGER previousJobOrder
        VARCHAR_255 tenant
    }
    csp_request {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 closedDate
        VARCHAR_255 description
        VARCHAR_255 modifiedDate
        VARCHAR_255 openDate
        VARCHAR_255 redmineId
        VARCHAR_255 requestDate
        VARCHAR_255 requestType
        VARCHAR_255 status
        BIGINT buis_ent_fkey
    }
    ctp_customer {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 clickToPayCustomerId
        VARCHAR_255 entity_id
        BIGINT business_entity_fkey
        VARCHAR_255 ctp_entity_status
    }
    ctp_payment {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 clickToPayPaymentInstumentId
        BIGINT ctcustomer_pkey
        BIGINT kit_pkey
        VARCHAR_255 ctp_kit_status
    }
    ctp_requestIdTracking {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 request_trace_ID
        VARCHAR_255 entity_id
        VARCHAR_255 kit_number
        VARCHAR_255 event
        VARCHAR_255 status_ctp
    }
    cust_profile {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 appguid
        VARCHAR_255 business_id
        VARCHAR_255 first_name
        BIT isExists
        VARCHAR_255 last_name
        VARCHAR_255 mobile_no
        DATETIME special_date
        VARCHAR_255 yapcode
        BIGINT business
        DATETIME full_kyc_date
        DATETIME fullKyc_first_load_dte
        DATETIME first_load_date
    }
    custom_fields {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        INTEGER domain_type
        VARCHAR_255 field
        BIGINT domain_key
        VARCHAR_255 value
        VARCHAR_255 aliasName
        VARCHAR_255 aliasPassword
        VARCHAR_255 cardAcceptorCity
        VARCHAR_255 cardAcceptorCountry
        VARCHAR_255 cardAcceptorName
        VARCHAR_255 cardAcceptorPostalCode
        VARCHAR_255 cardAcceptorState
        VARCHAR_255 consumerKey
        VARCHAR_255 ica
        VARCHAR_255 merchantId
        VARCHAR_255 p12FilePath
        VARCHAR_255 processorId
        VARCHAR_255 rtn
        VARCHAR_255 tenant
        VARCHAR_255 languageData
        VARCHAR_255 languageId
        VARCHAR_255 receiverAddress1
        VARCHAR_255 receiverAddress2
        VARCHAR_255 receiverAddressCity
        VARCHAR_255 receiverCountry
        VARCHAR_255 receiverDOB
        VARCHAR_255 receiverPhone
        VARCHAR_255 receiverPinCode
        VARCHAR_255 receiverState
        VARCHAR_255 senderAddress1
        VARCHAR_255 senderAddress2
        VARCHAR_255 senderDOB
        VARCHAR_255 state
        VARCHAR_255 channel
        VARCHAR_255 fundingSource
        VARCHAR_255 mastercardAssignedId
        VARCHAR_255 mcc
        VARCHAR_255 network
        VARCHAR_255 participationId
        VARCHAR_255 partnerId
        VARCHAR_255 paymentType
        VARCHAR_255 bank
        VARCHAR_255 clientEncId
        VARCHAR_255 clientEncKeyPath
        VARCHAR_255 encKeyAlias
        VARCHAR_255 encKeyPwd
        VARCHAR_255 encp12FilePath
    }
    customer_bt_limit {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 bt_limit
        BIGINT customer_fkey
    }
    customer_credit {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DOUBLE cash_limit
        BIT child_statement
        DOUBLE credit_limit
        INTEGER credit_acct_status
        BIGINT current_statement_customer_mapping
        BIGINT last_statement_customer_mapping
        DATETIME last_statement_generated_date
        DATETIME next_statement_date
        BIGINT card_type
        BIGINT customer_fkey
        DOUBLE bank_credit_limit
        VARCHAR_255 statement_day
        VARCHAR_255 fixed_due_day
        INTEGER due_days_from_statement
        VARCHAR_255 closure_reason
        DATETIME expiry_date
        DOUBLE repayment_percentage
        BIT credit_shield_insurance
        BIGINT billing_entity
        DATETIME account_closure_date
        TINYINT is_moratorium_enabled
    }
    customer_entity_mapping {
        BIGINT pkey
        DATETIME changed
        VARCHAR_64 changer
        DATETIME created
        VARCHAR_64 creator
        BIT deleted
        BIGINT version
        VARCHAR_64 customer_id
        INTEGER dpd
        INTEGER block_code
    }
    customer_income_category {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DOUBLE asset
        DOUBLE avg_credit_card_pay
        INTEGER no_of_children
        VARCHAR_255 company_website
        BIGINT entity_fkey
        INTEGER no_of_dependants
        INTEGER income_category
        VARCHAR_255 official_mail_id
        BIT married
        BIT metro
        DOUBLE monthly_emi
        DOUBLE monthly_income
        INTEGER no_credit_cards
        INTEGER no_loans
        DOUBLE rent_value
        BIT rented
        DOUBLE yearly_income
        BIGINT company_profile
    }
    customer_parameters {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 address
        VARCHAR_255 address2
        VARCHAR_255 city
        VARCHAR_255 contactNo
        VARCHAR_255 country
        VARCHAR_255 countryOfIssue
        VARCHAR_255 description
        VARCHAR_255 emailAddress
        VARCHAR_255 firstName
        INTEGER gender
        VARCHAR_255 idNumber
        VARCHAR_255 idType
        VARCHAR_255 lastName
        INTEGER pincode
        VARCHAR_255 state
        VARCHAR_255 title
        BIGINT business_fkey
    }
    customer_report_data {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 customer_Fkey
        DATE report_stamped_date
        DOUBLE current_balance
        DOUBLE wallet_balance
        DOUBLE amount_overdue
        DOUBLE principal_overdue
        DOUBLE interest_overdue
        DOUBLE fee_overdue
        DOUBLE other_overdue
        BIGINT number_of_days_pastdue
        DATE last_payment_date
        DOUBLE last_payment_amount
        DOUBLE credit_limit
        DOUBLE highest_amount_credit
        VARCHAR_255 internal_asset_class
        VARCHAR_255 external_asset_class
    }
    customer_revolver_trail {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DATETIME currentRevolverDate
        INTEGER currentRevolverLevel
        BIGINT customerFkey
        DATETIME previousRevolverDate
        INTEGER previousRevolverLevel
        INTEGER revolverLevelActionType
    }
    customer_spend_report {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 customer_id
        JSON statement_customer_mapping_fkeys
        INTEGER statement_notification
        VARCHAR_20 statement_date_mmyyyy
        VARCHAR_255 spend_report_file_name
        JSON business_entity_fkeys
    }
    customer_sub_limit_mapping {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DOUBLE allowedLimit
        BIGINT customerFkey
        VARCHAR_255 subLimitType
    }
    customer_trail {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 entityId
        DATETIME timestamp
        VARCHAR_255 updateType
        VARCHAR_510 updatedTo
        VARCHAR_255 externalTransactionId
        VARCHAR_255 updateAction
        BIGINT business_entity_key
        JSON meta_data
    }
    da_ds1_snapshot {
        BIGINT pkey
        DATETIME created
        BIGINT entity_pkey
        DECIMAL_12__2 int_acc
    }
    daily_accrual {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        BIT active
        DOUBLE balanceCreditAmount
        BIGINT bucketCustomerMappingPkey
        DOUBLE creditAmount
        BIGINT entityPkey
        DOUBLE interestAccuredDaily
        DOUBLE interestChargedDaily
        DOUBLE interestWaivedDaily
        DOUBLE interstRate
        DOUBLE totalInterestCharged
        DOUBLE totalInterestWaived
        BIGINT txnPkey
    }
    dd_rule {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        INTEGER card_level
        INTEGER company_profile
        DOUBLE credit_loan_limit
        BIGINT entity_fkey
        DOUBLE from_residual_income
        INTEGER from_credit_score
        DOUBLE metro_multiples_earnings_limit
        DOUBLE metro_rent_spend
        DOUBLE metro_spend
        DOUBLE non_metro_rent_spend
        DOUBLE non_metro_spend
        DOUBLE nonmetro_multiples_earnings_limit
        VARCHAR_255 pincode_ranges
        DOUBLE to_residual_income
        INTEGER to_credit_score
    }
    default_values {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 acquirerCountryCode
        VARCHAR_255 acquiringBin
        VARCHAR_255 amount
        VARCHAR_255 businessApplicationId
        VARCHAR_255 city
        VARCHAR_255 country
        VARCHAR_255 county
        VARCHAR_255 feeProgramIndicator
        VARCHAR_255 idCode
        VARCHAR_255 merchantCategoryCode
        VARCHAR_255 motoECIIndicator
        VARCHAR_255 name
        VARCHAR_255 panEntryMode
        VARCHAR_255 posConditionCode
        VARCHAR_255 recipientName
        VARCHAR_255 recipientPrimaryAccountNumber
        VARCHAR_255 referenceNumber
        VARCHAR_255 retrievalReferenceNumber
        VARCHAR_255 secondaryId
        VARCHAR_255 senderAccountNumber
        VARCHAR_255 senderAddress
        VARCHAR_255 senderCity
        VARCHAR_255 senderCountryCode
        VARCHAR_255 senderName
        VARCHAR_255 senderReference
        VARCHAR_255 senderStateCode
        VARCHAR_255 sourceOfFundsCode
        VARCHAR_255 state
        VARCHAR_255 systemsTraceAuditNumber
        VARCHAR_255 tenant
        VARCHAR_255 terminalId
        VARCHAR_255 transactionCurrencyCode
        VARCHAR_255 transactionFeeAmt
        VARCHAR_255 transactionIdentifier
        VARCHAR_255 type
        VARCHAR_255 zipCode
    }
    dispute {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DOUBLE amount
        TEXT description
        VARCHAR_255 disputeRef
        INTEGER disputeType
        VARCHAR_255 entityId
        VARCHAR_255 extTxnId
        VARCHAR_255 reason
        INTEGER status
        VARCHAR_255 url
        DOUBLE acceptedAmount
        VARCHAR_20 handling_type
        BIGINT parent_dispute
        DOUBLE reversedInterest
        DOUBLE refundReversalAmount
        DOUBLE adjustedDisputeAfterReversalOrRefund
        DOUBLE transactionAmount
        TINYINT isDisputeFeeReversalNeeded
    }
    dispute_trail {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        BIGINT customer_fkey
        VARCHAR_255 reference_id
        VARCHAR_255 dispute_reference_id
        VARCHAR_255 txn_type
        VARCHAR_255 action
        DOUBLE amount
    }
    dispute_transaction {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DOUBLE amount
        TEXT description
        VARCHAR_100 dispute_ref
        VARCHAR_255 entity_id
        TEXT reason
        VARCHAR_100 status
        BIGINT txn_ref
        VARCHAR_100 type
        VARCHAR_100 extTxnId
        BIT updated
        VARCHAR_255 url
        VARCHAR_255 url2
        INTEGER dispute_type
        BIGINT bus_ent_fkey
    }
    dpd_history {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        BIGINT customer_fkey
        BIGINT dpd
        VARCHAR_255 month
        VARCHAR_255 year
        INTEGER dpd_status
        DATE updated_date
    }
    driver {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 address1
        VARCHAR_255 address2
        VARCHAR_255 batchNumber
        VARCHAR_255 businessId
        VARCHAR_255 city
        VARCHAR_255 contactNumber
        VARCHAR_255 country
        DATETIME dob
        VARCHAR_255 email
        VARCHAR_255 firstName
        INTEGER gender
        VARCHAR_255 idNumber
        VARCHAR_255 idType
        VARCHAR_255 kitNumber
        VARCHAR_255 lastName
        VARCHAR_255 licenseNumber
        VARCHAR_255 licensePath
        VARCHAR_255 photoPath
        VARCHAR_255 state
        VARCHAR_255 title
        INTEGER zipCode
    }
    dynamic_fee_config {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 name
        VARCHAR_255 type
        VARCHAR_255 entity_id
        VARCHAR_255 ext_txn_id
        VARCHAR_255 card_category
        VARCHAR_255 fee_type
        TEXT data_blocks_config
        TEXT rule_expression
        TEXT transaction_matcher
        VARCHAR_255 parent_entity_id
        DATETIME expiration_date
        TINYINT is_active
        VARCHAR_255 status
        VARCHAR_255 latest_validation_info
        VARCHAR_255 expiration_date_template
        VARCHAR_255 match_type
        VARCHAR_255 sub_transaction_type_for_fee_action
        VARCHAR_255 transaction_type_for_fee_reversal
        VARCHAR_255 description_template
        VARCHAR_255 transaction_type_for_fee_action
    }
    ecollect_config {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 beneficiaryAccount
        VARCHAR_255 beneficiaryIMPSCode
        VARCHAR_255 beneficiaryName
        VARCHAR_255 business
        VARCHAR_255 ecollectCode
        VARCHAR_255 impsEnabled
        VARCHAR_255 product
        VARCHAR_255 senderAccount
        VARCHAR_255 senderAccountIMPSCode
        VARCHAR_255 senderAccountName
        VARCHAR_255 customerId
        VARCHAR_255 impsServiceUrl
        VARCHAR_255 senderAccountIFSCCode
        VARCHAR_255 transferType
    }
    employment_info {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 entityId
        VARCHAR_255 employmentIndustry
        VARCHAR_255 employmentType
        VARCHAR_255 employerName
        VARCHAR_255 employerAddress1
        VARCHAR_255 employerAddress2
        VARCHAR_255 employerAddress3
        VARCHAR_255 employerAddress4
        DOUBLE income
    }
    emv_card_type {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 cardVersion
        VARCHAR_255 cryptoVersionNumber
        VARCHAR_255 cvrDecline
        VARCHAR_255 tvrDecline
        VARCHAR_255 type
        BIT generateARPC
        BIT offlineEnabled
    }
    entity_config_override {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 type
        BIGINT value
        BIGINT entity_customer
    }
    entity_document_registry {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 entity_id
        VARCHAR_50 document_type
        VARCHAR_255 document_path
        VARCHAR_255 document_id
        VARCHAR_255 document_level
    }
    entity_limit {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DOUBLE currentMonth
        DOUBLE currentWeek
        DOUBLE currentYear
        BIGINT entity_pkey
        BIGINT entity
    }
    entity_property_history {
        BIGINT pkey
        DATETIME changed
        VARCHAR_64 changer
        DATETIME created
        VARCHAR_64 creator
        BIT deleted
        BIGINT version
        BIGINT customer_fkey
        VARCHAR_64 property
        VARCHAR_64 updated_property
        VARCHAR_64 existing_property
        JSON property_meta_data
    }
    exceptional_list {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 acceptorId
        BIT preAuthorized
        VARCHAR_255 terminalId
        VARCHAR_255 terminalNameLocation
        DATETIME validUpto
        BIGINT kit_fkey
        VARCHAR_255 acquirerId
        INTEGER txnCount
        INTEGER txnCountUsed
        BIT byPassLimits
        DOUBLE enhancedLimit
        VARCHAR_10 currency
    }
    external_transaction_req {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 entityId
        VARCHAR_255 extTxnId
        VARCHAR_255 intTxnId
        VARCHAR_256 status
    }
    failed_transaction {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 acquirer_country_code
        VARCHAR_255 acquirer_id
        DOUBLE amount
        VARCHAR_255 auth_code
        VARCHAR_255 bank_tid
        VARCHAR_255 bill_ref_no
        BIGINT combinedTxnRef
        DOUBLE conversionRate
        DOUBLE convertedAmount
        VARCHAR_255 description
        VARCHAR_255 entityId
        VARCHAR_255 ext_txn_id
        BIGINT from_wallet
        DOUBLE fromWalletBalance
        VARCHAR_255 kit_no
        VARCHAR_255 mcc
        TINYINT network_type
        VARCHAR_255 original_txn_id
        VARCHAR_255 otherPartyBusiness
        VARCHAR_255 otherPartyId
        VARCHAR_255 otherPartyName
        VARCHAR_255 rrn
        VARCHAR_255 sor_txn_id
        VARCHAR_255 stan
        VARCHAR_255 txn_sub_category
        BIGINT terminal_id
        BIGINT to_wallet
        DOUBLE toWalletBalance
        DOUBLE transactionAmount
        VARCHAR_255 transaction_currency_code
        DATETIME transaction_date
        VARCHAR_255 transactionFees
        TINYINT tx_status
        BIGINT tx_ref
        VARCHAR_255 transaction_currency_string_code
        TINYINT txnOrigin
        SMALLINT txnType
        BIGINT wallet
        VARCHAR_15 errorCode
    }
    favorites {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DOUBLE amount
        VARCHAR_255 fromEntityId
        INTEGER operatorCode
        VARCHAR_255 toContactNo
        VARCHAR_255 toEntityId
        INTEGER txnType
    }
    fee {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 description
        VARCHAR_255 fee_name
        BIT is_tax
    }
    fee_cardtype_mapping {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        BIGINT card_type
        BIGINT default_fee_mapping
        BIGINT fee_event_mapping
    }
    fee_draft {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 entity_id
        VARCHAR_255 external_transaction_id
        VARCHAR_255 parent_external_transaction_id
        DOUBLE transaction_amount
        VARCHAR_255 sub_transaction_type
        VARCHAR_255 description
    }
    fee_event_mapping {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 event_type
        VARCHAR_255 fee_type
    }
    fee_group_config {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DATETIME expiry_date
        VARCHAR_255 group_id
        VARCHAR_255 group_name
        VARCHAR_255 status
    }
    fee_group_mapping {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 group_id
        BIGINT default_fee_mapping
        BIGINT fee_type
    }
    fee_limit {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DOUBLE amount
        BIT is_absolute
        DOUBLE lower_bound
        DOUBLE upper_bound
        BIGINT fee_key
    }
    fee_master_config {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 fee_name
        VARCHAR_255 fee_type
        VARCHAR_255 fee_parameter
        VARCHAR_255 fee_frequency
        VARCHAR_255 fee_value_id
        VARCHAR_255 absolute_type
        VARCHAR_255 range_type
        VARCHAR_255 fee_description
        VARCHAR_255 fee_sub_type
        VARCHAR_255 rule_name
    }
    fee_transaction {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DOUBLE amount
        VARCHAR_255 description
        BIGINT parent_txn_id
        INTEGER txn_type
        BIGINT fromWallet_pkey
        BIGINT toWallet_pkey
    }
    fee_value_config {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 fee_value_id
        DOUBLE percentage_value
        DOUBLE fees
        DOUBLE min_fees
        DOUBLE max_fees
        DOUBLE min_amount
        DOUBLE max_Amount
        INTEGER from_range
        INTEGER to_range
    }
    fee_waiver_log {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DOUBLE waiver_amount
        VARCHAR_255 fee_transaction_id
        BIGINT dynamic_fee_config_fkey
        BIGINT customer_fkey
        VARCHAR_255 card_category
        VARCHAR_255 fee_type
        DOUBLE fee_amount
        VARCHAR_255 description
    }
    flyway_schema_history {
        INTEGER installed_rank
        VARCHAR_50 version
        VARCHAR_200 description
        VARCHAR_20 type
        VARCHAR_1000 script
        INTEGER checksum
        VARCHAR_100 installed_by
        TIMESTAMP installed_on
        INTEGER execution_time
        TINYINT success
    }
    forex_config {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 parent_bank_name
        DOUBLE exchg_rate
        VARCHAR_255 description
        VARCHAR_255 dest_crncy
        INTEGER dest_crncy_cde
        VARCHAR_255 src_crncy
        INTEGER src_crncy_cde
        DOUBLE sell_exchg_rate
        DOUBLE ask_rate
        DOUBLE bid_rate
    }
    forex_config_archive {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 parent_bank_name
        DOUBLE exchg_rate
        VARCHAR_255 description
        VARCHAR_255 dest_crncy
        INTEGER dest_crncy_cde
        BIGINT original_pkey
        VARCHAR_255 src_crncy
        INTEGER src_crncy_cde
        DOUBLE sell_exchg_rate
        DOUBLE ask_rate
        DOUBLE bid_rate
    }
    forex_cr_config {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 parent_bank_name
        DOUBLE exchg_rate
        VARCHAR_255 description
        VARCHAR_255 dest_crncy
        INTEGER dest_crncy_cde
        DOUBLE sell_exchg_rate
        VARCHAR_255 src_crncy
        INTEGER src_crncy_cde
    }
    forex_cr_config_archive {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 parent_bank_name
        DOUBLE exchg_rate
        VARCHAR_255 description
        VARCHAR_255 dest_crncy
        INTEGER dest_crncy_cde
        BIGINT original_pkey
        DOUBLE sell_exchg_rate
        VARCHAR_255 src_crncy
        INTEGER src_crncy_cde
    }
    forex_exchange_config_exch_house {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 description
        VARCHAR_255 dest_crncy
        INTEGER dest_crncy_cde
        INTEGER absolute
        INTEGER forex_type
        DOUBLE markup_rate
        DOUBLE max_amt
        DOUBLE max_markup
        VARCHAR_255 mcc
        DOUBLE min_amt
        DOUBLE min_markup
        VARCHAR_255 src_crncy
        INTEGER src_crncy_cde
        INTEGER txn_type
        BIGINT channel_fkey
        DATE valid_from
        DATE valid_to
        BIGINT entity_fkey
        VARCHAR_255 avoid_markup_for_txnTypes
    }
    forex_ibr_slab_config {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DOUBLE buy_slab_rate
        VARCHAR_255 currency
        DOUBLE max_amount
        DOUBLE min_amount
        DOUBLE sell_slab_rate
        BIGINT original_pkey
        VARCHAR_50 destination_currency
        VARCHAR_50 rate_type
    }
    forex_transaction {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DOUBLE amount
        VARCHAR_255 bankName
        DOUBLE conversionRate
        DATETIME conversionRateDateTime
        BIGINT conversionRatePkey
        DOUBLE convertedAmount
        VARCHAR_255 corporate
        VARCHAR_255 description
        INTEGER destinationCrncyCode
        VARCHAR_255 destinationCurrency
        INTEGER forexType
        BIGINT fromTxnId
        DOUBLE markUpApplied
        DOUBLE markUpRate
        DATETIME markUpRateDateTime
        BIGINT markUpRateKey
        INTEGER markUpType
        DOUBLE serviceTax
        DOUBLE serviceTaxPercentage
        INTEGER sourceCrncyCode
        VARCHAR_255 sourceCurrency
        BIGINT toTxnId
        BIGINT from_transaction_fkey
        BIGINT to_transaction_fkey
        DOUBLE transactionAmount
        VARCHAR_255 transactionCurrencyCode
        DOUBLE transactionFee
        DOUBLE appliedConversionRate
        VARCHAR_25 discountPaise
        DOUBLE originalConversionRate
        VARCHAR_255 rateType
        DOUBLE tcsRate
        DOUBLE tcsAmount
    }
    frm_acknowledgement_trial {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        TINYINT deleted
        BIGINT version
        VARCHAR_255 host_id
        VARCHAR_255 sys_time
        VARCHAR_255 event_id
        VARCHAR_255 trans_date
        VARCHAR_255 msg_type
        VARCHAR_255 cust_id
        VARCHAR_255 card_no
        VARCHAR_255 proc_code
        DOUBLE trans_amount
        VARCHAR_255 response_code
        VARCHAR_255 card_type_flg
        VARCHAR_255 txn_crncy_code
        VARCHAR_255 channel
        VARCHAR_255 succ_fail_flag
        VARCHAR_255 merchant_name
        VARCHAR_255 merchant_id
        VARCHAR_255 terminal_id
        VARCHAR_255 pos_entry_mode
        VARCHAR_255 country_code
        VARCHAR_255 card_bin_num
        VARCHAR_255 partner
    }
    fss_merchant_data_req_res {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 accountIdentifier
        VARCHAR_255 amount
        VARCHAR_255 bin
        VARCHAR_255 cardExpDate
        VARCHAR_255 currency
        VARCHAR_255 date
        VARCHAR_255 ipAddress
        VARCHAR_255 kitNumber
        VARCHAR_255 last4
        VARCHAR_255 merchantAcqBin
        VARCHAR_255 merchantCountry
        VARCHAR_255 merchantId
        VARCHAR_255 merchantName
        VARCHAR_255 merchantUrl
        VARCHAR_255 notifyCallErrorMsg
        BIT notifyCallSuccess
        VARCHAR_255 otp
        VARCHAR_255 productCode
        VARCHAR_255 recurringExpiry
        VARCHAR_255 recurringFrequency
        VARCHAR_255 txnType
        VARCHAR_255 uniqueRefNo
    }
    fss_reg_req_res {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 accountId
        VARCHAR_255 action
        VARCHAR_255 brand
        VARCHAR_255 cardHolderName
        VARCHAR_255 cardNumberEnc
        VARCHAR_255 cardStatus
        VARCHAR_255 cardExpiryDate
        VARCHAR_255 dcmsREFID
        VARCHAR_255 ecomStatus
        VARCHAR_255 encValue
        VARCHAR_255 contactNo
        VARCHAR_255 response
        VARCHAR_255 status
        VARCHAR_255 tenant
        VARCHAR_255 tnxDate
        VARCHAR_255 udf1
        VARCHAR_255 kitNo
        VARCHAR_255 udf3
        VARCHAR_255 resultCode
    }
    fund_transfer_configuration {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 from_account_no
        INTEGER fund_transfer_type
        VARCHAR_255 transaction_type
        INTEGER fund_transfer_version
        VARCHAR_100 fund_transfer_channel
        VARCHAR_100 fund_transfer_code
        INTEGER account_payment_category
        VARCHAR_255 narration
    }
    fund_transfers {
        BIGINT pkey
        TIMESTAMP created
        VARCHAR_50 creator
        DATETIME changed
        VARCHAR_50 changer
        INTEGER version
        BIT deleted
        VARCHAR_50 fromEntityId
        VARCHAR_50 toEntityId
        VARCHAR_50 fromProductId
        VARCHAR_50 description
        DOUBLE amount
        DOUBLE transactionFees
        VARCHAR_50 externalTransactionId
        VARCHAR_50 txnId
        VARCHAR_50 businessType
        VARCHAR_50 business
        VARCHAR_50 beneficiaryAccount
        VARCHAR_50 beneficiaryAccountType
        VARCHAR_50 beneficiaryIfsc
        VARCHAR_50 fundTransferBank
        VARCHAR_50 fromTenant
        VARCHAR_50 toTenant
        VARCHAR_1024 exceptions
        VARCHAR_512 message
        VARCHAR_10 transactionCurrency
        INTEGER transactionType
        INTEGER transactionOrigin
        INTEGER txnStatus
        INTEGER retryCount
    }
    fundpost_authorization_message {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 acqInstId
        VARCHAR_255 amount
        VARCHAR_255 authCode
        VARCHAR_255 cardHolderBillingCurrencyCode
        VARCHAR_255 cardNumber
        VARCHAR_255 crdr
        VARCHAR_255 dateTimeTransaction
        VARCHAR_255 ext_txn_id
        VARCHAR_255 issInstId
        VARCHAR_255 kit
        VARCHAR_255 mcc
        VARCHAR_255 networkType
        VARCHAR_255 originalRrn
        VARCHAR_255 originalStan
        VARCHAR_255 originalTxnDate
        VARCHAR_255 originatorId
        VARCHAR_255 originatorLocation
        VARCHAR_255 originatorName
        VARCHAR_255 reason
        VARCHAR_255 rrn
        VARCHAR_255 settlementCurrencyCode
        VARCHAR_255 stan
        INTEGER status
        VARCHAR_255 terminalId
        VARCHAR_255 txnCurrencyCode
        VARCHAR_255 txnDate
    }
    fundpost_response_message {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 acqInstId
        VARCHAR_255 amount
        VARCHAR_255 authCode
        VARCHAR_255 cardHolderBillingCurrencyCode
        VARCHAR_255 cardNumber
        VARCHAR_255 crdr
        VARCHAR_255 dateTimeTransaction
        VARCHAR_255 ext_txn_id
        VARCHAR_255 issInstId
        VARCHAR_255 kit
        VARCHAR_255 mcc
        VARCHAR_255 networkType
        VARCHAR_255 originalRrn
        VARCHAR_255 originalStan
        VARCHAR_255 originalTxnDate
        VARCHAR_255 originatorId
        VARCHAR_255 originatorLocation
        VARCHAR_255 originatorName
        VARCHAR_255 reason
        VARCHAR_255 rrn
        VARCHAR_255 settlementCurrencyCode
        VARCHAR_255 stan
        INTEGER status
        VARCHAR_255 terminalId
        VARCHAR_255 txnCurrencyCode
        VARCHAR_255 txnDate
    }
    funds_request {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DOUBLE amount
        VARCHAR_255 businessEntityId
        VARCHAR_255 businessId
        VARCHAR_255 businessType
        VARCHAR_255 description
        VARCHAR_255 fromEntityId
        VARCHAR_255 fromProductId
        BIGINT fundRequestNumber
        VARCHAR_255 productId
        INTEGER status
        VARCHAR_255 toEntityId
        VARCHAR_255 transactionOrigin
        VARCHAR_255 transactionType
        INTEGER yapcode
        BIGINT transaction_split_fkey
    }
    fx_customer_data {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 applicationDate
        VARCHAR_255 cityOfBirth
        VARCHAR_255 countryOfBirth
        VARCHAR_255 countryOfTaxResidence
        VARCHAR_255 countryOfTravel
        VARCHAR_255 fatherName
        VARCHAR_255 identificationType
        VARCHAR_255 motherMaidenName
        VARCHAR_255 passportExpiryDate
        VARCHAR_255 passportIssueDate
        VARCHAR_255 passportIssuedAt
        VARCHAR_255 pot
        VARCHAR_255 taxDeclaration
        VARCHAR_255 taxINumber
        VARCHAR_255 travelAddField1
        VARCHAR_255 travelAddField10
        VARCHAR_255 travelAddField2
        VARCHAR_255 travelAddField3
        VARCHAR_255 travelAddField4
        VARCHAR_255 travelAddField5
        VARCHAR_255 travelAddField6
        VARCHAR_255 travelAddField7
        VARCHAR_255 travelAddField8
        VARCHAR_255 travelAddField9
        VARCHAR_255 travelDuration
        VARCHAR_255 travelType
        BIGINT customer_fkey
        VARCHAR_255 customerCategory
        VARCHAR_255 nationality
        VARCHAR_255 nomineeName
        VARCHAR_255 nomineeRelationShip
        VARCHAR_255 passportType
        VARCHAR_255 tripEndDate
        VARCHAR_255 tripStartDate
        VARCHAR_100 passportNo
    }
    fx_customer_data_archive {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 applicationDate
        VARCHAR_255 cityOfBirth
        VARCHAR_255 countryOfBirth
        VARCHAR_255 countryOfTaxResidence
        VARCHAR_255 countryOfTravel
        VARCHAR_255 customerCategory
        VARCHAR_255 fatherName
        VARCHAR_255 identificationType
        VARCHAR_255 motherMaidenName
        VARCHAR_255 nationality
        VARCHAR_255 nomineeName
        VARCHAR_255 nomineeRelationShip
        BIGINT originalPkey
        VARCHAR_255 passportExpiryDate
        VARCHAR_255 passportIssueDate
        VARCHAR_255 passportIssuedAt
        VARCHAR_255 passportType
        VARCHAR_255 pot
        VARCHAR_255 taxDeclaration
        VARCHAR_255 taxINumber
        VARCHAR_255 travelAddField1
        VARCHAR_255 travelAddField10
        VARCHAR_255 travelAddField2
        VARCHAR_255 travelAddField3
        VARCHAR_255 travelAddField4
        VARCHAR_255 travelAddField5
        VARCHAR_255 travelAddField6
        VARCHAR_255 travelAddField7
        VARCHAR_255 travelAddField8
        VARCHAR_255 travelAddField9
        VARCHAR_255 travelDuration
        VARCHAR_255 travelType
        VARCHAR_255 tripEndDate
        VARCHAR_255 tripStartDate
        BIGINT customer_fkey
        VARCHAR_100 passportNo
    }
    fx_deal_booking_archive {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DOUBLE txn_amount
        DOUBLE current_balance
        INTEGER current_status
        DOUBLE previous_balance
        INTEGER previous_status
        VARCHAR_255 txn_ref
        BIGINT fx_deal_fkey
    }
    fx_dealbooking {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 accno
        VARCHAR_255 branchuserid
        VARCHAR_255 branchusername
        VARCHAR_255 businesssegment
        VARCHAR_255 cbsrefno
        VARCHAR_255 comments
        VARCHAR_255 currencypair
        DOUBLE currentbalance
        VARCHAR_255 custbuysell
        VARCHAR_255 customercode
        VARCHAR_255 customerid
        VARCHAR_255 customername
        VARCHAR_255 dealtype
        VARCHAR_255 fcamt
        VARCHAR_255 groupcode
        VARCHAR_255 homebranch
        VARCHAR_255 iseefc
        VARCHAR_255 maturitydate
        VARCHAR_255 maturitystatus
        VARCHAR_255 murexdealno
        VARCHAR_255 optiondate
        VARCHAR_255 outrighttimeopt
        VARCHAR_255 paycorrcode
        DOUBLE previousbalance
        VARCHAR_255 fcrate
        VARCHAR_255 reccorrcode
        VARCHAR_255 role
        VARCHAR_255 rupeeeqvt
        INTEGER status
        VARCHAR_255 tenor
        VARCHAR_255 totinramt
        VARCHAR_255 transdate
        VARCHAR_255 transno
        VARCHAR_255 transstatus
        VARCHAR_255 transtime
        VARCHAR_255 transtypedesc
    }
    gcm_device_binding {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 appGuid
        VARCHAR_255 gcmId
        VARCHAR_255 mobileNumber
        VARCHAR_255 referenceId
    }
    gl_accounting_event {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 entity_id
        VARCHAR_100 event
        TEXT_COLLATE__utf8mb4_unicode_ci_ payload
        VARCHAR_20 status
        BIT is_customer_written_off
        BIT is_customer_npa
        TEXT_COLLATE__utf8mb4_unicode_ci_ error_message
        INTEGER retry_count
    }
    global_restriction {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 fieldName
        DOUBLE fieldValue
        INTEGER restrictionType
    }
    holidays {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DATE holiday_date
        VARCHAR_255 type
        VARCHAR_255 holiday_name
    }
    html_template_config {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        BIGINT card_type
        VARCHAR_255 template_name
        LONGBLOB template_content
    }
    international_preference {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        INTEGER atm
        VARCHAR_255 contact1
        VARCHAR_255 contact2
        VARCHAR_255 allowed_countries
        INTEGER ecom
        VARCHAR_255 email1
        VARCHAR_255 email2
        INTEGER international
        DOUBLE allowed_limit
        INTEGER pos
        BIGINT customer_fkey
        INTEGER dcc
        VARCHAR_255 alias_name
        INTEGER contactless
        VARCHAR_255 fourth_line
        VARCHAR_255 limit_currency
        VARCHAR_255 secondary_kit_no
        BIGINT allowed_rule_fkey
        BIGINT disallowed_rule_fkey
        BIT locked
        VARCHAR_255 aliasName
        BIGINT allowedRuleConfiguration
        VARCHAR_255 contactNo1
        VARCHAR_255 contactNo2
        BIGINT customer
        BIGINT disallowedRuleConfiguration
        VARCHAR_255 emailAddress1
        VARCHAR_255 emailAddress2
        VARCHAR_255 limitCurrency
        DOUBLE allowed_cash_limit
        BIGINT kit_fkey
        VARCHAR_255 cardArtNo
        DOUBLE cashLimit
        VARCHAR_255 country
        VARCHAR_255 fourthLine
        VARCHAR_255 secKitNo
        INTEGER tokenization
        INTEGER upi
    }
    iso_country_currency_code {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        INTEGER networkType
        VARCHAR_255 country
        VARCHAR_255 currencyName
        INTEGER decimalPoints
        INTEGER defaultCurrencyCode
        INTEGER isoCountryCode
        INTEGER isoCurrencyCode
        VARCHAR_255 isoCurrencyStringCode
        VARCHAR_255 threeDigitCountry
        VARCHAR_255 twoDigitCountry
        VARCHAR_50 isdCode
    }
    job_entity_status_trail {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 job_id
        VARCHAR_255 job_name
        INTEGER job_entity_status
        VARCHAR_255 entity_id
        VARCHAR_255 description
        INTEGER retryCount
    }
    job_scheduler_trail {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 job_name
        DATETIME job_start_time
        DATETIME job_end_time
        INTEGER job_status
        VARCHAR_255 description
        VARCHAR_255 business
        VARCHAR_255 job_id
        BIGINT total_records
        BIGINT success_count
        BIGINT failure_count
    }
    kit {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 card_no
        VARCHAR_255 kit_no
        VARCHAR_255 securitycode
        INTEGER status
        BIGINT account_provider_fkey
        BIGINT bus_kit_fkey
        BIGINT merchant_fkey
        BIGINT holder_fkey
        DATETIME expiry_date
        LONGBLOB enc_card_no
        LONGBLOB enc_expiry_date
        LONGBLOB enc_security_code
        INTEGER card_type
        INTEGER network_type
        VARCHAR_255 pin_offset
        VARCHAR_255 pinblock
        VARCHAR_255 pin_offset_pos
        BIGINT emvCardType_pkey
        BIGINT branch_fkey
        INTEGER emboss_status
        VARCHAR_255 product
        VARCHAR_255 serial_no
        VARCHAR_255 description
        BIGINT wallet_fkey
        DATE security_code_date
        VARCHAR_10 security_code_card
        DATE security_code_card_date
        VARCHAR_10 bin
        DATE activation_date
        VARCHAR_100 encrypted_hex_card_no
        VARCHAR_255 awb_No
        VARCHAR_255 delivery_vendor
        BIT is_prism_enabled
        VARCHAR_50 prism_pinoffset
        INTEGER delivery_status
        VARCHAR_255 old_kit_no
        VARCHAR_255 renewal_status
        VARCHAR_1000 renewal_description
        BIT is_secondary
        VARCHAR_510 kmaas_encrypted_card_no
        VARCHAR_510 hash_card_no
    }
    kit_details {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        BIGINT kit_fkey
        VARCHAR_255 embossed_file_name
        DATETIME embossed_date
        VARCHAR_255 pin_file_name
        DATETIME pin_date
        VARCHAR_255 form_factor
        DATETIME physical_converted_date
        VARCHAR_10 tag_black_listed
        VARCHAR_10 tag_low_balance
        VARCHAR_50 printer_code
    }
    kit_holder {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        INTEGER kit_holder_type
        BIGINT kit_holder_fkey
    }
    kit_renewal {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DATETIME activeFrom
        DATETIME expiryDate
        VARCHAR_255 kitNumber
        DATETIME renewalDate
        BIT renewed
        DATETIME renewedKitExpiry
        INTEGER status
    }
    kyc_details {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 description
        VARCHAR_255 expiry_date
        VARCHAR_255 kyc_type
        VARCHAR_255 registered_date
        VARCHAR_255 validity
        BIGINT businessentity_fkey
    }
    last_generated_carddetail {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 last_generated_card_no
        VARCHAR_255 last_generated_kit_no
        VARCHAR_255 product
        BIGINT bin_fkey
        VARCHAR_255 merchant
        VARCHAR_255 holder
        BIGINT master_key
    }
    lien_mark {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 entity_id
        DOUBLE lien_amount
        VARCHAR_255 lien_type
        VARCHAR_255 txn_type
        VARCHAR_255 ext_txn_id
    }
    lien_trial {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        TINYINT deleted
        BIGINT version
        DOUBLE amount
        INTEGER lienType
        VARCHAR_255 extTxnId
        VARCHAR_255 typeName
        BIGINT customer_fkey
        VARCHAR_100 req_id
    }
    limit_utilised {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        BIGINT customer_fkey
        BIGINT parent_fkey
        BIGINT last_txn_fkey
        DATETIME next_statement_date
        DOUBLE limit_utilised
    }
    limit_utilised_AUD {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        BIGINT customer_fkey
        BIGINT parent_fkey
        BIGINT last_txn_fkey
        DATETIME next_statement_date
        DOUBLE limit_utilised
        INTEGER REV
        TINYINT REVTYPE
    }
    loadrequest {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 Description
        VARCHAR_255 entityid
        BIT is_debit
        DOUBLE loadamount
    }
    loan_book {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 emi
        DOUBLE interest_rate
        DOUBLE funding_amount
        VARCHAR_255 funding_entity
        VARCHAR_255 gst
        VARCHAR_255 interestRate
        DOUBLE limit_blocked
        VARCHAR_255 loan_account_no
        VARCHAR_255 loan_amount
        VARCHAR_255 loan_ref_no
        VARCHAR_255 loan_request_id
        VARCHAR_255 loan_rule_id
        INTEGER loanStatus
        DOUBLE processingFee
        INTEGER origin
        INTEGER type
        VARCHAR_255 tenure
        VARCHAR_255 total_gst
        VARCHAR_255 total_interest
        BIGINT customer_fkey
    }
    loan_book_aud {
        BIGINT pkey
        INTEGER REV
        TINYINT REVTYPE
        DECIMAL_12__2 emi
        BIGINT entity_fkey
        DECIMAL_12__2 interest_rate
        DECIMAL_12__2 last_emi_date
        VARCHAR_255 loan_account_no
        DECIMAL_12__2 loan_amount
        INTEGER no_of_months
    }
    loan_detail {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DOUBLE cancelledAmount
        DOUBLE loanAmount
        VARCHAR_255 loanId
        VARCHAR_255 principalOutstanding
        DATETIME loanCreatedDate
        BIGINT customer_fkey
        VARCHAR_255 status
        DATETIME next_installment_date
    }
    loan_emi {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DATETIME bill_date
        DOUBLE closing_principal
        DOUBLE emi_amount
        INTEGER status
        DOUBLE gst
        INTEGER installment_no
        DOUBLE interest
        DOUBLE late_fees
        DOUBLE opening_principal
        DOUBLE other_fees
        DOUBLE other_fees_gst
        DOUBLE principal
        BIGINT loan_fkey
    }
    loan_pre_closure_reqs {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DATETIME closureDate
        VARCHAR_255 paymentId
        DOUBLE preclosureFees
        DOUBLE preclosureFeesGst
        DOUBLE preclosureGstAmount
        DOUBLE preclosureInterestAmount
        DOUBLE preclosurePrincipalAmount
        VARCHAR_255 requestId
        DOUBLE statementGeneratedAmount
        INTEGER status
        DOUBLE totalPayableAmount
        DOUBLE unpaidGst
        DOUBLE unpaidInterest
        DOUBLE unpaidLateFees
        DOUBLE unpaidLateFeesGst
        DOUBLE unpaidPreEmiGst
        DOUBLE unpaidPreEmiInterest
        DOUBLE unpaidProcessingFees
        DOUBLE unpaidProcessingFeesGst
        DOUBLE unpaidReschedulingFees
        DOUBLE unpaidReschedulingFeesGst
        BIGINT customer_fkey
        BIGINT loan_fkey
    }
    loan_repay_req {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 amount
        DOUBLE latePaymentFee
        VARCHAR_255 loanId
        VARCHAR_255 paymentId
        VARCHAR_255 reason
        INTEGER status
        DOUBLE surplusAmount
    }
    loan_reschedule_reqs {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 request_id
        INTEGER rescheduleType
        VARCHAR_255 rescheduleValue
        DOUBLE statementGeneratedAmount
        INTEGER status
        BIGINT customer_fkey
        BIGINT loan_fkey
    }
    loan_statement_mapping {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DOUBLE currentInstallmentAmount
        VARCHAR_255 currentInstallmentNo
        DOUBLE loanAmount
        DOUBLE principalOutstanding
        DOUBLE principalPaid
        VARCHAR_255 totalNoOfInstallments
        BIGINT customer_fkey
        BIGINT stmt_pkey
        VARCHAR_255 loanId
        DOUBLE charges
        DOUBLE totalAmount
        DOUBLE totalPaid
        DOUBLE interestRate
        INTEGER noOfRepayments
        DOUBLE emiAmount
        DOUBLE currentInstallmentPrincipal
        DOUBLE currentInstallmentInterest
    }
    loan_transaction {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DECIMAL_12__2 after_emi_principal
        DECIMAL_12__2 amount
        DECIMAL_12__2 before_emi_principal
        DECIMAL_12__2 fees
        DECIMAL_12__2 interest
        BIGINT loan_fkey
        INTEGER no_of_months
        INTEGER type
    }
    loan_transaction_mapping {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DOUBLE amountConvertedToLoan
        DOUBLE cancelledAmount
        VARCHAR_255 loanId
        BIGINT statement_transactions
        BIGINT customer_fkey
    }
    loan_txn_mapping {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        INTEGER status
        BIGINT loan_request
        BIGINT statement_transactions
    }
    master_authorization_message {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 accountIdentification1
        VARCHAR_255 accountIdentification2
        VARCHAR_255 acquiringCountryCode
        VARCHAR_255 acquiringInstitutionCode
        VARCHAR_255 additionalAmount
        VARCHAR_255 additionalResponseData
        VARCHAR_255 adviceReasonCode
        VARCHAR_255 authorizationIdResponse
        VARCHAR_255 cardAcceptorId
        VARCHAR_255 cardAcceptorNameLocation
        VARCHAR_255 cardAcceptorTerminalId
        VARCHAR_255 cardHolderBillingAmount
        VARCHAR_255 cardSeqNumber
        VARCHAR_255 cardholderBillingConversionRate
        VARCHAR_255 cardholderBillingCurrencyCode
        VARCHAR_255 conversionDate
        VARCHAR_255 dateLocalTransaction
        VARCHAR_255 dateTimeTransaction
        VARCHAR_255 expiryDate
        VARCHAR_255 feesAmount
        VARCHAR_255 forwardingInstitutionCode
        VARCHAR_255 mcc
        VARCHAR_255 mti
        VARCHAR_255 networkManagementCode
        VARCHAR_255 pan
        VARCHAR_255 pointOfServiceConditionCode
        VARCHAR_255 posDataCode
        VARCHAR_255 posEntryMode
        VARCHAR_255 processingCode
        VARCHAR_255 replacementAmount
        VARCHAR_255 responseCode
        VARCHAR_255 rrn
        VARCHAR_255 serviceConditionCode
        VARCHAR_255 settlementAmount
        VARCHAR_255 settlementConversionRate
        VARCHAR_255 settlementCurrencyCode
        VARCHAR_255 settlementDate
        VARCHAR_255 stan
        VARCHAR_255 timeLocalTransaction
        VARCHAR_255 transactionAmount
        VARCHAR_255 transactionCurrencyCode
        INTEGER updated
        VARCHAR_255 networkData
        VARCHAR_255 kitNo
        VARCHAR_255 description
        VARCHAR_50 originalDataElement
        VARCHAR_100 encryptedHexCardNo
        VARCHAR_20 panSerialNumber
        TINYINT isTokenized
        VARCHAR_255 ecomAcsTranId
        VARCHAR_10 eciIndicator
    }
    master_pass_response {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 TransferRequestId
        VARCHAR_255 nw_ref_no
        VARCHAR_255 response_code
        VARCHAR_255 description
        VARCHAR_255 txn_settlement_date
        VARCHAR_255 txn_submit_datetime
        VARCHAR_255 stan
        VARCHAR_255 txn_type
        VARCHAR_255 TransferTransactionReference
        VARCHAR_255 transferTransactionHistoryTransactionNetworkReferenceNumber
        VARCHAR_255 transferTransactionHistoryTransactionResponseCode
        VARCHAR_255 transferTransactionHistoryTransactionResponseDescription
        VARCHAR_255 transferTransactionHistoryTransactionSettlementDate
        VARCHAR_255 transferTransactionHistoryTransactionSubmitDateTime
        VARCHAR_255 transferTransactionHistoryTransactionSystemTraceAuditNumber
        VARCHAR_255 transferTransactionHistoryTransactionType
        VARCHAR_255 reqTranId
    }
    mastercard_send_req {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 amount
        VARCHAR_255 apiType
        VARCHAR_255 channel
        VARCHAR_255 currency
        VARCHAR_255 entity
        VARCHAR_255 fundingSource
        VARCHAR_255 mcc
        VARCHAR_255 participantCardAcceptorId
        VARCHAR_255 participantCustomerServiceContactInfo
        VARCHAR_255 partnerId
        VARCHAR_255 paymentOriginationCountry
        VARCHAR_255 paymentType
        VARCHAR_255 recipientAccountNo
        VARCHAR_255 recipientAccountUri
        VARCHAR_255 recipientAddressCity
        VARCHAR_255 recipientAddressCountry
        VARCHAR_255 recipientAddressCountrySubdivision
        VARCHAR_255 recipientAddressLine1
        VARCHAR_255 recipientAddressLine2
        VARCHAR_255 recipientAddressPostalCode
        VARCHAR_255 recipientDob
        VARCHAR_255 recipientEmail
        VARCHAR_255 recipientFirstName
        VARCHAR_255 recipientLastName
        VARCHAR_255 recipientMiddleName
        VARCHAR_255 recipientNameOnAccount
        VARCHAR_255 recipientNationality
        VARCHAR_255 recipientPhone
        VARCHAR_255 sanctionScreeningOverride
        VARCHAR_255 senderAccountUri
        VARCHAR_255 senderAddressCity
        VARCHAR_255 senderAddressCountry
        VARCHAR_255 senderAddressCountrySubdivision
        VARCHAR_255 senderAddressLine1
        VARCHAR_255 senderAddressLine2
        VARCHAR_255 senderAddressPostalCode
        VARCHAR_255 senderDob
        VARCHAR_255 senderEmail
        VARCHAR_255 senderFirstName
        VARCHAR_255 senderLastName
        VARCHAR_255 senderMiddleName
        VARCHAR_255 senderNationality
        VARCHAR_255 senderPhone
        VARCHAR_255 transferReference
        TINYINT isTokenized
        TINYINT eligible
        VARCHAR_255 issuerName
        VARCHAR_255 cardType
        VARCHAR_255 issuerCountryCode
        VARCHAR_255 fundsAvailability
        VARCHAR_255 currencyCode
    }
    mastercard_send_res {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 amount
        VARCHAR_255 currency
        VARCHAR_255 externalReferenceNo
        VARCHAR_255 network
        VARCHAR_255 networkStatusCode
        VARCHAR_255 networkStatusDescription
        VARCHAR_255 originalStatus
        VARCHAR_255 recipientAccount
        VARCHAR_255 resourceType
        VARCHAR_255 responseCode
        VARCHAR_255 rrn
        VARCHAR_255 stan
        VARCHAR_255 statementDescriptor
        VARCHAR_255 statusReason
        VARCHAR_255 transactionLocalDateTime
        VARCHAR_255 txnId
        VARCHAR_255 txnStatus
        VARCHAR_255 txnType
        VARCHAR_255 uniqueReferenceNumber
        BIGINT mastercard_send_req_fkey
        DATETIME txnTDateTime
        VARCHAR_255 correlationId
        INTEGER httpStatusCode
    }
    mcc_product_mapping {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 allowed_mcc
        BIGINT product_fkey
        VARCHAR_255 dis_allowed_mcc
        TEXT acquirer_ids
        TEXT merchant_ids
        TEXT terminal_ids
        BIGINT corporate_fkey
    }
    mcc_to_fee {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        BIGINT fee_pkey
        BIGINT mcc_pkey
    }
    membership_fee_tracker {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 description
        DOUBLE fee
        BIT isWavedOff
        BIGINT customer_fkey
        DATETIME nextApplicableDate
    }
    merchant_category {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_10 mccCode
        VARCHAR_255 merchantCategory
        VARCHAR_255 merchantTypes
    }
    merchant_category_code {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 description
        VARCHAR_255 master_mcc
        INTEGER merchant_category
        VARCHAR_255 visa_mcc
        VARCHAR_255 m2p_code
        VARCHAR_100 merchant_group
    }
    merchant_tag {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 description
        VARCHAR_255 tagName
    }
    merchant_tag_mapping {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        BIGINT business_entity_fkey
        BIGINT merchant_tag_fkey
    }
    moratorium {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        BIGINT customer_fkey
        DATETIME start_date
        DATETIME end_date
        INTEGER min_days
        INTEGER max_days
        VARCHAR_255 reference_id
        VARCHAR_255 status
        VARCHAR_255 creation_reason
        VARCHAR_255 termination_reason
    }
    mp_qr_request {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 additionalMessage
        VARCHAR_255 amount
        VARCHAR_255 cardAcceptorId
        VARCHAR_255 cardAcceptorName
        VARCHAR_255 channel
        VARCHAR_255 currency
        VARCHAR_255 deviceId
        VARCHAR_255 fundingSource
        VARCHAR_255 location
        VARCHAR_255 mastercardAssignedId
        VARCHAR_255 network
        VARCHAR_255 participationId
        VARCHAR_255 partnerId
        VARCHAR_255 paymentOriginationCountry
        VARCHAR_255 paymentType
        VARCHAR_255 recipientAccountUri
        VARCHAR_255 recipientCity
        VARCHAR_255 recipientCountry
        VARCHAR_255 recipientCountrySubdivision
        VARCHAR_255 recipientEmail
        VARCHAR_255 recipientFirstName
        VARCHAR_255 recipientLastName
        VARCHAR_255 recipientLine1
        VARCHAR_255 recipientLine2
        VARCHAR_255 recipientMcc
        VARCHAR_255 recipientMiddleName
        VARCHAR_255 recipientPhone
        VARCHAR_255 recipientPostalCode
        VARCHAR_255 referenceNumber
        VARCHAR_255 senderAccountUri
        VARCHAR_255 senderCity
        VARCHAR_255 senderCountry
        VARCHAR_255 senderCountrySubdivision
        VARCHAR_255 senderDateOfBirth
        VARCHAR_255 senderEmail
        VARCHAR_255 senderFirstName
        VARCHAR_255 senderLastName
        VARCHAR_255 senderLine1
        VARCHAR_255 senderLine2
        VARCHAR_255 senderMiddleName
        VARCHAR_255 senderPhone
        VARCHAR_255 senderPostalCode
        VARCHAR_255 transactionLocalDateTime
        VARCHAR_255 transferReference
        VARCHAR_255 kitNo
    }
    mp_qr_response {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 currency
        VARCHAR_255 network
        VARCHAR_255 networkStatusCode
        VARCHAR_255 networkStatusDescription
        VARCHAR_255 originalStatus
        VARCHAR_255 recipientAccount
        VARCHAR_255 retrievalReference
        VARCHAR_255 senderAccount
        VARCHAR_255 stan
        VARCHAR_255 status
        VARCHAR_255 statusReason
        VARCHAR_255 transactionLocalDateTime
        VARCHAR_255 transferReference
        VARCHAR_255 type
        VARCHAR_255 uniqueReferenceNumber
        VARCHAR_255 value
    }
    mvisa_receive_advice_req {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 authIdResponse
        VARCHAR_255 messageType
        VARCHAR_255 rejectionCode
        VARCHAR_255 responseCode
        VARCHAR_255 billId
        VARCHAR_255 billIdFormat
        VARCHAR_255 consumerName
        VARCHAR_255 consumerPAN
        INTEGER decimalPositionIndicator
        VARCHAR_255 encConsumerName
        VARCHAR_255 encConsumerPAN
        VARCHAR_255 encMerchantPAN
        VARCHAR_255 localTransactionDate
        VARCHAR_255 localTransactionTime
        VARCHAR_255 merchantPAN
        DECIMAL_19__2 originatorBIN
        VARCHAR_255 originatorCountryCode
        VARCHAR_255 refId
        DECIMAL_19__2 retrievalReferenceNumber
        VARCHAR_255 systemTraceAuditNumber
        DECIMAL_19__2 transactionAmount
        VARCHAR_255 transactionCurrencyCode
        DECIMAL_19__2 transactionFeeAmount
        VARCHAR_255 transmissionDateTime
        INTEGER velocityLimitIndicator
        VARCHAR_255 visaTransactionId
    }
    mvisa_receive_mp_req_res {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        INTEGER decimalPositionIndicator
        VARCHAR_255 localTransactionDate
        VARCHAR_255 localTransactionTime
        DECIMAL_19__2 originatorBIN
        VARCHAR_255 originatorCountryCode
        DECIMAL_19__2 retrievalReferenceNumber
        VARCHAR_255 systemTraceAuditNumber
        DECIMAL_19__2 transactionAmount
        VARCHAR_255 transactionCurrencyCode
        VARCHAR_255 transmissionDateTime
        INTEGER velocityLimitIndicator
        VARCHAR_255 visaTransactionId
        VARCHAR_255 authIdResponse
        VARCHAR_255 billId
        VARCHAR_255 billIdFormat
        VARCHAR_255 consumerName
        VARCHAR_255 consumerPAN
        VARCHAR_2550 encConsumerName
        VARCHAR_2550 encConsumerPAN
        VARCHAR_2550 encMerchantPAN
        VARCHAR_255 merchantPAN
        VARCHAR_255 receiverTransactionId
        VARCHAR_255 refId
        VARCHAR_255 responseCode
        DECIMAL_19__2 transactionFeeAmount
        VARCHAR_255 mcc
    }
    mvisa_transaction_req {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 acquirerCountryCode
        VARCHAR_255 acquiringBin
        VARCHAR_255 retrievalReferenceNumber
        VARCHAR_255 systemsTraceAuditNumber
        VARCHAR_255 amount
        VARCHAR_255 businessApplicationId
        VARCHAR_255 feeProgramIndicator
        VARCHAR_255 localTransactionDateTime
        VARCHAR_255 merchantCategoryCode
        VARCHAR_255 recipientName
        VARCHAR_255 recipientPrimaryAccountNumber
        VARCHAR_255 referenceNumber
        VARCHAR_255 secondaryId
        VARCHAR_255 senderAccountNumber
        VARCHAR_255 senderAddress
        VARCHAR_255 senderCity
        VARCHAR_255 senderCountryCode
        VARCHAR_255 senderName
        VARCHAR_255 senderReference
        VARCHAR_255 senderStateCode
        VARCHAR_255 sourceOfFundsCode
        VARCHAR_255 transactionCurrencyCode
        VARCHAR_255 transactionFeeAmt
        VARCHAR_255 transactionIdentifier
        BIGINT card_acceptor_fkey
        BIGINT point_of_service_fkey
        BIGINT purchase_identifier_fkey
        VARCHAR_255 kitNo
        VARCHAR_255 purposeOfPayment
        VARCHAR_255 issuerName
        VARCHAR_255 cardType
        VARCHAR_255 senderPostalCode
        VARCHAR_255 pushFundsAllowed
        VARCHAR_255 fastFundsAllowed
        VARCHAR_255 issuerCountryCode
        VARCHAR_255 currencyCode
    }
    mvisa_transaction_response {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 action_code
        VARCHAR_255 approval_code
        VARCHAR_255 errorMessage
        VARCHAR_255 feeProgramIndicator
        VARCHAR_255 merchantCategoryCode
        VARCHAR_255 response_code
        VARCHAR_255 retrievalReferenceNumber
        VARCHAR_255 transaction_identifier
        VARCHAR_255 transmission_date_time
        BIGINT card_acceptor_fkey
        BIGINT mvisa_transaction_req_fkey
        BIGINT purchase_identifier_fkey
        VARCHAR_255 reqTranId
        VARCHAR_255 correlationId
        INTEGER httpStatusCode
        VARCHAR_100 transactionQueryStatus
    }
    ncmc_autopay_mandate {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 payerVPA
        VARCHAR_255 entity_id
        VARCHAR_255 threshold_amount
        VARCHAR_255 topup_amount
        DATETIME expiry
        DATETIME last_executed_date
        VARCHAR_255 status_mandate
        VARCHAR_255 UMN
        BIGINT business_entity_fkey
    }
    ncmc_autopay_request_audit {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 txn_id
        VARCHAR_255 mandate_event
        VARCHAR_255 entity_id
        VARCHAR_255 status_autopay
        VARCHAR_255 update_fields
    }
    neo_customer_data {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        TEXT cifNumber
        VARCHAR_255 corporate
        VARCHAR_255 entityId
        VARCHAR_255 application_id
        TEXT personal_id
        TEXT national_id
        BIT staff_flag
        VARCHAR_255 staff_id
        VARCHAR_255 nationality
        VARCHAR_255 nationality_doi
        VARCHAR_255 nationality_poi
        VARCHAR_255 contract_number
        VARCHAR_512 hashCifNumber
        VARCHAR_512 hashPersonalId
        VARCHAR_512 hashNationalId
    }
    neo_transaction {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 accountNo
        VARCHAR_255 acquirerCountryCode
        DOUBLE amount
        VARCHAR_255 authCode
        DOUBLE balance
        VARCHAR_255 bankTxnId
        VARCHAR_255 billRefNo
        BIGINT combinedTxnRef
        DOUBLE convertedAmount
        VARCHAR_255 description
        VARCHAR_255 externalTransactionId
        VARCHAR_255 kitNo
        VARCHAR_255 limitCurrencyCode
        VARCHAR_255 mcc
        INTEGER networkType
        VARCHAR_255 otherPartyBusiness
        VARCHAR_255 otherPartyId
        VARCHAR_255 otherPartyName
        VARCHAR_255 rrn
        VARCHAR_255 stan
        VARCHAR_255 transactionCurrencyCode
        VARCHAR_255 transactionFees
        INTEGER transactionStatus
        BIGINT txRef
        INTEGER txnOrigin
        INTEGER txnType
        DATETIME transactionDate
    }
    netc_authorization_message {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 amount
        VARCHAR_255 merchantId
        VARCHAR_255 msgId
        VARCHAR_255 orgId
        VARCHAR_255 response
        VARCHAR_255 ts
        VARCHAR_255 txId
        VARCHAR_255 txnId
        VARCHAR_255 type
        VARCHAR_255 vehicleTagId
        VARCHAR_255 vehicleTid
        VARCHAR_255 merchantGeoCode
        VARCHAR_255 merchantName
        VARCHAR_255 merchantType
        VARCHAR_255 refId
        INTEGER kitNo
    }
    netc_tag_req_res {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 excCode
        INTEGER retryAttempts
        VARCHAR_255 status
        VARCHAR_255 tagId
    }
    network_restricted_fields {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        INTEGER network
        VARCHAR_255 restricted_field
        VARCHAR_255 restricted_field_name
    }
    nominee_info {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 accountNo
        VARCHAR_255 corporate
        VARCHAR_255 entityId
        VARCHAR_255 guardianName
        BIT isMinor
        DATETIME nomineeDOB
        VARCHAR_255 nomineeName
        VARCHAR_255 nomineeRelationship
    }
    notification {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 entity_id
        INTEGER notified
        DATE notified_date
        INTEGER notification_category
        BIGINT remainder_sent_days
    }
    notify_auth_status {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        INTEGER status
        VARCHAR_255 txnRefNo
        BIGINT customer_fkey
    }
    npa_customer_mapping {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        INTEGER npa_flag
        DATETIME npa_date
        INTEGER npa_source
        BIGINT customer_fkey
        VARCHAR_255 source_account_number
        VARCHAR_255 ext_asset_type
        DOUBLE provision_amount
        DATETIME last_modified_date
        VARCHAR_255 reason
        BIGINT last_statement_txn_pkey_to_run_accounting
        DATETIME npa_date_with_inclusive_due_date
    }
    otp {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        INTEGER attempts
        VARCHAR_255 entityId
        VARCHAR_255 mobileNo
        INTEGER otp
        DATETIME timeStamp
        INTEGER valid
        VARCHAR_255 encryptedotp
        VARCHAR_255 otpType
        INTEGER resent
    }
    otp_attempts {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        INTEGER attempts
        VARCHAR_255 entityId
        VARCHAR_255 mobileNo
        INTEGER generatedAttempts
    }
    outstanding_details {
        BIGINT pkey
        DATETIME changed
        VARCHAR_64 changer
        DATETIME created
        VARCHAR_64 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 entity_id
        VARCHAR_255 outstanding_type
        DOUBLE total_outstanding
        DOUBLE total_principal
        DATE write_off_date
        BIGINT last_stmt_txn_pkey_for_accounting
    }
    outstanding_details_trail {
        BIGINT pkey
        INTEGER REV
        TINYINT REVTYPE
        VARCHAR_255 entity_id
        VARCHAR_255 outstanding_type
        DOUBLE total_outstanding
        DOUBLE total_principal
        DATE write_off_date
        BIGINT last_stmt_txn_pkey_for_accounting
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
    }
    password_kit_mapping {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 password
        BIGINT kitfkey
        DATETIME expDate
        INTEGER attempts
    }
    payment_manager_reqest {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 action
        DOUBLE amount
        VARCHAR_255 authCode
        VARCHAR_255 billRefNo
        VARCHAR_255 businessEntityId
        VARCHAR_255 businessType
        VARCHAR_255 contactNo
        VARCHAR_255 description
        VARCHAR_255 exception
        VARCHAR_255 externalTransactionId
        VARCHAR_255 firstName
        VARCHAR_255 fromEntityId
        VARCHAR_255 merchantData
        VARCHAR_255 productId
        VARCHAR_255 retrivalReferenceNo
        VARCHAR_255 senderCardNo
        DOUBLE tipAmount
        VARCHAR_255 toEntityId
        VARCHAR_255 transactionOrigin
        VARCHAR_255 transactionType
        BIGINT txId
        INTEGER txnStatus
        INTEGER networkType
        INTEGER yapcode
        INTEGER networkStatusFetchCounter
        VARCHAR_255 senderName
        VARCHAR_255 senderPostalCode
        VARCHAR_255 senderStreet
        VARCHAR_255 senderAddress
        VARCHAR_255 senderPhone
        VARCHAR_255 senderEmail
        VARCHAR_255 senderCity
        VARCHAR_255 senderStateCode
        VARCHAR_255 senderCountryCode
        VARCHAR_255 originalTransactionMcc
        VARCHAR_255 originalTransactionNumber
        VARCHAR_255 originalTransactionMerchantName
    }
    physical_statement_request {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        INTEGER status
        BIGINT customer_fkey
        BIGINT stmt_customer
    }
    pin_attempt_entry {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        INTEGER noofAttempt
        BIGINT kit_fkey
        INTEGER count
        BIGINT be_fkey
    }
    point_of_service {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 moto_eci_indicator
        VARCHAR_255 pan_entry_mode
        VARCHAR_255 pos_condition_code
    }
    pre_close_loan_details {
        BIGINT pkey
        DATETIME changed
        VARCHAR_64 changer
        DATETIME created
        VARCHAR_64 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 entity_id
        VARCHAR_255 loan_id
        LONGTEXT pre_close_details
    }
    preferences {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        INTEGER atm
        VARCHAR_255 contact1
        VARCHAR_255 contact2
        VARCHAR_255 allowed_countries
        INTEGER ecom
        VARCHAR_255 email1
        VARCHAR_255 email2
        INTEGER international
        DOUBLE allowed_limit
        INTEGER pos
        BIGINT customer_fkey
        INTEGER dcc
        INTEGER contactless
        VARCHAR_255 alias_name
        VARCHAR_255 fourth_line
        BIGINT allowed_rule_fkey
        BIGINT disallowed_rule_fkey
        VARCHAR_50 limit_currency
        VARCHAR_50 secondary_kit_no
        DOUBLE allowed_cash_limit
        BIT locked
        BIGINT kit_fkey
        VARCHAR_255 cardArtNo
        VARCHAR_10 preferred_language
        INTEGER upi
    }
    product {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 product_name
        VARCHAR_255 product_id
        VARCHAR_255 yse_id
        BIGINT corporate_fkey
        VARCHAR_255 crncy_cde
    }
    push_transaction_request {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 acquirerCountryCode
        VARCHAR_255 acquiringBin
        VARCHAR_255 retrievalReferenceNumber
        VARCHAR_255 systemsTraceAuditNumber
        VARCHAR_255 amount
        VARCHAR_255 businessApplicationId
        VARCHAR_255 localTransactionDateTime
        VARCHAR_255 merchantCategoryCode
        VARCHAR_255 recipientName
        VARCHAR_255 recipientPrimaryAccountNumber
        VARCHAR_255 senderAccountNumber
        VARCHAR_255 senderAddress
        VARCHAR_255 senderCity
        VARCHAR_255 senderCountryCode
        VARCHAR_255 senderName
        VARCHAR_255 senderReference
        VARCHAR_255 senderStateCode
        VARCHAR_255 sourceOfFundsCode
        VARCHAR_255 transactionCurrencyCode
        VARCHAR_255 transactionFeeAmt
        VARCHAR_255 transactionIdentifier
        BIGINT card_acceptor_fkey
        VARCHAR_255 kitNo
    }
    push_transaction_response {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 action_code
        VARCHAR_255 approval_code
        VARCHAR_255 errorMessage
        VARCHAR_255 response_code
        VARCHAR_255 transaction_identifier
        VARCHAR_255 transmission_date_time
        BIGINT push_transaction_request_fkey
        VARCHAR_255 reqTranId
    }
    push_txn_id {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 reference_number
        VARCHAR_255 type
    }
    recent_transaction {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 amount
        VARCHAR_255 authorization1
        VARCHAR_255 authorization2
        VARCHAR_255 authorization3
        VARCHAR_255 fromEntityId
        VARCHAR_255 operatorCode
        VARCHAR_255 qrCode
        VARCHAR_255 serviceProvider
        VARCHAR_255 tip
        VARCHAR_255 toContactNo
        INTEGER txnType
        VARCHAR_255 utilityType
    }
    registration_attempted {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 id_number
        VARCHAR_255 id_type
        BIGINT business_entity_fkey
        INTEGER monthly_attempt
        INTEGER yearly_attempt
        INTEGER overall_attempt
        INTEGER daily_attempt
    }
    repayment_reversal_trial {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 action_type
        BIGINT customer_fkey
        BIGINT statement_transaction_fKey
        TEXT payload
    }
    replaced_tag_trail {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        TINYINT deleted
        BIGINT version
        VARCHAR_255 customerId
        VARCHAR_255 vehicleId
        VARCHAR_100 from_agent
        VARCHAR_100 from_sub_agent
        VARCHAR_100 new_kit_no
        VARCHAR_100 card_type
        VARCHAR_50 profile_id
        VARCHAR_100 to_agent
        VARCHAR_100 to_sub_agent
        VARCHAR_255 replaced_kit_no
    }
    revolver_category {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        BIT balance_transfer_allowed
        BIT cash_knockoff_allowed
        TINYBLOB disallowed_rule_configuration
        VARCHAR_255 disallowed_txn_types
        BIT emi_allowed
        BIT enable_revolving_bucket
        BIT loan_on_card_allowed
        BIT longuespace_allowed
        BIT offers_allowed
        VARCHAR_255 revolver_category
        INTEGER revolver_level
        BIT reward_points_allowed
        BIT immediate_due_date
        BIT entire_outstanding_loan_allowed
    }
    revolver_customer_mapping {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        BIGINT customer_fkey
        BIGINT dpd
        DATETIME dpd_updated_date
        BIGINT revolver
        DATETIME first_dpd_date
        VARCHAR_255 asset_type
        VARCHAR_50 external_asset_type
        DOUBLE provision_amount
        DATETIME last_modified_date
        VARCHAR_255 worst_external_asset_type
        BIT is_internal_asset_higher
    }
    rule {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 description
        INTEGER entity_type
        VARCHAR_255 name
        VARCHAR_255 rule
        INTEGER action
        BIGINT channel_pkey
    }
    rule_bucket_mapping {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 rule_bucket_mapping_name
        BIGINT bucket
        BIGINT entity_customer
        BIGINT rule
        BIGINT entity_fkey
    }
    rule_business_mapping {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        BIT dcc
        BIT ecom_wo_acs
        BIT ecom_wo_cvv2
        BIT fallback
        BIT mag_stripe_terminal
        BIT moto
        BIT pre_auth
        BIT transit
        BIGINT rule_fkey
        TINYINT mag_stripe_nopin
        TINYINT emv_nopin
        TINYINT si
        BIT vsc
        TINYINT mag_stripe_withpin
    }
    rule_configuration {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 acquirerGrouping
        VARCHAR_255 countryGrouping
        VARCHAR_255 mccGrouping
        VARCHAR_255 merchantGrouping
        VARCHAR_255 perTxnLimit
        VARCHAR_255 terminalGrouping
        VARCHAR_255 txnGrouping
        VARCHAR_255 txnOrigin
    }
    rule_group {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 rule_group_description
        VARCHAR_255 rule_group_name
    }
    rule_grouping {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        BIGINT rule_group
        BIGINT rule_values
    }
    rule_rewards_mapping {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        INTEGER pointsForAmount
        BIGINT cardType_pkey
        BIGINT entity_customer
        BIGINT rule
        VARCHAR_45 disallowedMcc
    }
    rule_values {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 rule_value_fromformat
        VARCHAR_255 rule_value
        VARCHAR_255 rule_value_toformat
        VARCHAR_255 rule_value_name
        VARCHAR_255 rule_value_type
    }
    rupay_authorization_message {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 accountIdentification1
        VARCHAR_255 accountIdentification2
        VARCHAR_255 acquiringCountryCode
        VARCHAR_255 acquiringInstitutionCode
        VARCHAR_255 additionalAmount
        VARCHAR_255 additionalResponseData
        VARCHAR_255 adviceReasonCode
        VARCHAR_255 authorizationIdResponse
        VARCHAR_255 cardAcceptorId
        VARCHAR_255 cardAcceptorNameLocation
        VARCHAR_255 cardAcceptorTerminalId
        VARCHAR_255 cardHolderBillingAmount
        VARCHAR_255 cardSeqNumber
        VARCHAR_255 cardholderBillingConversionRate
        VARCHAR_255 cardholderBillingCurrencyCode
        VARCHAR_255 conversionDate
        VARCHAR_255 dateLocalTransaction
        VARCHAR_255 dateTimeTransaction
        VARCHAR_255 expiryDate
        VARCHAR_255 feesAmount
        VARCHAR_255 forwardingInstitutionCode
        VARCHAR_255 mcc
        VARCHAR_255 networkManagementCode
        VARCHAR_255 pan
        VARCHAR_255 pointOfServiceConditionCode
        VARCHAR_255 posDataCode
        VARCHAR_255 posEntryMode
        VARCHAR_255 processingCode
        VARCHAR_255 replacementAmount
        VARCHAR_255 responseCode
        VARCHAR_255 rrn
        VARCHAR_255 serviceConditionCode
        VARCHAR_255 settlementAmount
        VARCHAR_255 settlementConversionRate
        VARCHAR_255 settlementCurrencyCode
        VARCHAR_255 settlementDate
        VARCHAR_255 stan
        VARCHAR_255 timeLocalTransaction
        VARCHAR_255 transactionAmount
        VARCHAR_255 transactionCurrencyCode
        VARCHAR_255 mti
        INTEGER updated
        VARCHAR_255 kitNo
        VARCHAR_255 description
        VARCHAR_50 originalDataElement
        VARCHAR_100 encryptedHexCardNo
        VARCHAR_20 panSerialNumber
        TINYINT isTokenized
        JSON authentication
        VARCHAR_255 ecomAcsTranId
        VARCHAR_10 eciIndicator
    }
    rupay_billing_details {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 billNo
        VARCHAR_255 consumerId
        VARCHAR_255 convenienceFeePercentage
        VARCHAR_255 loyalityNumber
        VARCHAR_255 merchantAccountNumber
        VARCHAR_255 merchantIfscCode
        VARCHAR_255 mobileNo
        VARCHAR_255 payloadFormIndicator
        VARCHAR_255 pointOfInitiationMethod
        VARCHAR_255 purpose
        VARCHAR_255 refernceId
        VARCHAR_255 remitterInstrumentId
        VARCHAR_255 remitterInstrumentType
        VARCHAR_255 remitterName
        VARCHAR_255 storeId
        VARCHAR_255 tipOrConvenienceFeeAmount
        VARCHAR_255 tipOrConvenienceFeeIndicator
    }
    rupay_issuer_request {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 acquiringInstitutionCode
        VARCHAR_255 cardAcceptorId
        VARCHAR_255 cardAcceptorName
        VARCHAR_255 cardAcceptorTerminalId
        VARCHAR_255 fraudScore
        VARCHAR_255 mcc
        VARCHAR_255 pan
        VARCHAR_255 panMode
        VARCHAR_255 posConditionCode
        VARCHAR_255 posEntryCode
        VARCHAR_255 productCode
        VARCHAR_255 senderCardNumber
        VARCHAR_255 tranId
        DECIMAL_19__2 txnAmount
        BIGINT bill_fkey
        BIGINT pos_fkey
        VARCHAR_255 rrn
        VARCHAR_255 stan
        VARCHAR_255 reqTranId
        VARCHAR_255 kitNo
    }
    rupay_issuer_response {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 action
        VARCHAR_255 authCode
        VARCHAR_255 responseCode
        VARCHAR_255 retrivalReferenceNo
        VARCHAR_255 status
        VARCHAR_255 tranId
        VARCHAR_255 txnId
        BIGINT request_fkey
    }
    rupay_pos_data {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 cardCaptureCapability
        VARCHAR_255 cardDataInputCapability
        VARCHAR_255 cardDataInputMode
        VARCHAR_255 cardDataOutputCapability
        VARCHAR_255 cardPresentData
        VARCHAR_255 cardholderAuthenticationCapability
        VARCHAR_255 cardholderAuthenticationEntity
        VARCHAR_255 cardholderAuthenticationMethod
        VARCHAR_255 cardholderPresentData
        VARCHAR_255 merchantAddressPosition
        VARCHAR_255 pinCaptureCapability
        VARCHAR_255 terminalDataOutputCapability
        VARCHAR_255 terminalOperationEnvironment
        VARCHAR_255 zipCodePosition
    }
    scheme_info {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 entityId
        VARCHAR_255 productScheme
        VARCHAR_255 productId
        VARCHAR_255 schemeId
        VARCHAR_255 schemeDescription
    }
    security_key {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 iv
        VARCHAR_255 key_byte1
        VARCHAR_255 key_string
        VARCHAR_255 key_version
        VARCHAR_255 salt
    }
    service_request {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        BIT absolute
        DOUBLE amount
        VARCHAR_255 card_category
        VARCHAR_255 entity_id
        VARCHAR_255 external_transaction_id
        DOUBLE fees
        INTEGER payment_status
        VARCHAR_255 to_card_network_type
        VARCHAR_255 to_card_number
        VARCHAR_255 txn_type
    }
    session_tokens {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        TEXT token
        DATETIME expiry_time
        VARCHAR_255 provider
    }
    settlement_request {
        BIGINT pkey
        DATETIME changed
        VARCHAR_20 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 entity_id
        DOUBLE offer_amount
        DATETIME entry_date
        DATETIME expiry_date
        VARCHAR_255 reason
        VARCHAR_100 status
        VARCHAR_255 message
        VARCHAR_100 inducer
        VARCHAR_255 settlement_status
    }
    shedlock {
        VARCHAR_64 name
        TIMESTAMP lock_until
        TIMESTAMP locked_at
        VARCHAR_255 locked_by
    }
    sms_balance_sent {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        VARCHAR_255 from_mobile_no
        VARCHAR_255 to_mobile_no
        BIGINT version
    }
    special_dates {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        BIGINT customer_fkey
        DATETIME date
        INTEGER date_type
    }
    spend_report {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        BIGINT statement_customer_mapping_fkey
        BIGINT customer_fkey
        DOUBLE total_credit
        DOUBLE total_debit
        DOUBLE emi_debit
        DOUBLE emi_principle
        DOUBLE emi_interest
        DOUBLE emi_other_charges
        DOUBLE emi_limit_blocked_amount
        DOUBLE tax
        DOUBLE other_charges
        DOUBLE cash
        DOUBLE purchase
        DOUBLE fees
        DOUBLE interest
        DOUBLE interest_waivedoff
        DOUBLE limit_available
        DOUBLE excess_amount
        VARCHAR_255 masked_card_number
        VARCHAR_255 kit_number
        BIT is_billing_entity
        DATETIME spend_report_date
        VARCHAR_255 spend_report_file_name
        BIT is_notification_sent
        BIT is_pdf_required
    }
    stage_pg_transaction {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 status
        BIGINT entity_fkey
        BIGINT pg_response_fkey
    }
    statement_apportionment_history {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        BIGINT customer_fkey
        DOUBLE pre_balance
        DOUBLE post_balance
        VARCHAR_255 statement_due_type
        BIGINT statement_mapping
        BIGINT credit_txn
        VARCHAR_255 repayment_type
        DATE knock_off_date
        DOUBLE knock_off_amount
    }
    statement_customer_mapping {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DOUBLE cash
        DOUBLE current_statement_amount
        DATETIME customer_due_date
        BIGINT customer_fkey
        DATETIME due_date
        DOUBLE emi_debit
        DOUBLE emi_interest
        DOUBLE emi_limit_blocked_amount
        DOUBLE emi_other_charges
        DOUBLE emi_principle
        DOUBLE interest
        DOUBLE interest_waivedoff
        DOUBLE last_statement_balance
        DOUBLE min_due
        DOUBLE other_charges
        INTEGER statement_notification
        DOUBLE purchase
        BIT revolver
        VARCHAR_255 reward_points_accumulated
        VARCHAR_255 reward_points_last_stmt
        VARCHAR_255 reward_points_lapsed
        VARCHAR_255 reward_points_total
        INTEGER sms_notification_sent
        DATETIME statement_date
        VARCHAR_255 statement_date_mmyyyy
        INTEGER physical_statement_request
        VARCHAR_255 stmt_file_name
        DOUBLE total_credit
        DOUBLE total_debit
        DOUBLE tax
        DOUBLE statement_balance
        DATETIME start_date
        DOUBLE amt_converted_to_emi
        INTEGER statement_date_revolver_level
        INTEGER due_date_revolver_level
        DOUBLE fees
        VARCHAR_255 statement_id
        DOUBLE limit_available
        VARCHAR_45 accounting_status
        DOUBLE excess_amount
        VARCHAR_255 masked_card_number
        VARCHAR_255 kit_number
        DOUBLE min_due_balance
        DOUBLE dispute_credit
        JSON statement_meta_data
        DOUBLE carry_forward_fees
    }
    statement_date_request {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 entity_id
        VARCHAR_255 previous_statement_day
        INTEGER statement_day
        INTEGER due_day
        VARCHAR_255 due_day_type
        TINYINT apply_to_existing_cards
        INTEGER status
    }
    statement_due_history {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        BIGINT customer_fkey
        VARCHAR_255 statement_month
        DATETIME due_date
        DOUBLE min_due
        DOUBLE total_due
        BIT minDue_paid_before_due
        INTEGER minDue_paid
        DOUBLE repayments
        BIGINT statement_mapping
        BIGINT late_fee_charged
        DATE late_fee_updated_date
    }
    statement_transactions {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 account_no
        VARCHAR_255 acquirer_id
        VARCHAR_255 auth_code
        DOUBLE balance_amount
        BIT billed
        BIGINT transaction_bucket
        DOUBLE bucket_from_balance
        DOUBLE bucket_to_balance
        BIGINT business_fkey
        VARCHAR_255 card_no
        VARCHAR_255 country
        BIGINT customer_bucket
        BIGINT customer_fkey
        VARCHAR_255 ext_txn_id
        VARCHAR_255 int_txn_id
        DOUBLE interest_amount
        DATETIME interest_calculated_from
        DOUBLE interest_rate
        DATETIME interest_calculated_to
        DOUBLE interest_waived
        VARCHAR_255 international
        VARCHAR_255 kit_no
        INTEGER knocked_off
        VARCHAR_255 mcc
        VARCHAR_255 merchant_id
        VARCHAR_255 merchant_location
        VARCHAR_255 merchant_name
        BIGINT parent_transaction
        INTEGER reward_points
        INTEGER reward_push_status
        VARCHAR_255 rrn
        DOUBLE service_tax
        VARCHAR_255 stan
        VARCHAR_255 terminal_id
        DATETIME transaction_date
        DOUBLE transaction_amount
        VARCHAR_255 txn_type
        VARCHAR_255 txn_crncy_cde
        BIGINT txn_customer_fkey
        VARCHAR_255 txn_origin
        VARCHAR_255 txn_sub_type
        VARCHAR_255 txn_description
        VARCHAR_255 universal_crncy_amt
        VARCHAR_255 wallet_crncy_cde
        BIGINT statement_mapping
        DECIMAL_12__2 avg_monthly_spend
        VARCHAR_255 loan_id
        INTEGER txn_sub_code
        DOUBLE lien_amount
        VARCHAR_45 accounting_status
        DOUBLE min_due_percentage
        DATETIME billing_date
        DATETIME last_modified_date
        DOUBLE over_limit_balance
        VARCHAR_36 short_ext_txn_id
    }
    statement_transactions_AUD {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 account_no
        VARCHAR_255 acquirer_id
        VARCHAR_255 auth_code
        DOUBLE balance_amount
        BIT billed
        BIGINT transaction_bucket
        DOUBLE bucket_from_balance
        DOUBLE bucket_to_balance
        BIGINT business_fkey
        VARCHAR_255 card_no
        VARCHAR_255 country
        BIGINT customer_bucket
        BIGINT customer_fkey
        VARCHAR_255 ext_txn_id
        VARCHAR_255 int_txn_id
        DOUBLE interest_amount
        DATETIME interest_calculated_from
        DOUBLE interest_rate
        DATETIME interest_calculated_to
        DOUBLE interest_waived
        VARCHAR_255 international
        VARCHAR_255 kit_no
        INTEGER knocked_off
        VARCHAR_255 mcc
        VARCHAR_255 merchant_id
        VARCHAR_255 merchant_location
        VARCHAR_255 merchant_name
        BIGINT parent_transaction
        INTEGER reward_points
        INTEGER reward_push_status
        VARCHAR_255 rrn
        DOUBLE service_tax
        VARCHAR_255 stan
        VARCHAR_255 terminal_id
        DATETIME transaction_date
        DOUBLE transaction_amount
        VARCHAR_255 txn_type
        VARCHAR_255 txn_crncy_cde
        BIGINT txn_customer_fkey
        VARCHAR_255 txn_origin
        VARCHAR_255 txn_sub_type
        VARCHAR_255 txn_description
        VARCHAR_255 universal_crncy_amt
        VARCHAR_255 wallet_crncy_cde
        BIGINT statement_mapping
        VARCHAR_255 loan_id
        INTEGER txn_sub_code
        VARCHAR_45 accounting_status
        DOUBLE min_due_percentage
        DOUBLE lien_amount
        DATETIME billing_date
        DOUBLE over_limit_balance
        VARCHAR_255 short_ext_txn_id
        INTEGER REV
        TINYINT REVTYPE
    }
    sub_limit {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        BIT absolute
        DOUBLE fee
        DOUBLE maxAmount
        DOUBLE maxLimit
        DOUBLE maxFee
        DOUBLE minAmount
        DOUBLE minFee
        VARCHAR_255 subLimitType
        BIGINT bucket
    }
    sub_txn_type_config {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        INTEGER decimal_places
        VARCHAR_255 rounding_mode
        INTEGER txn_sub_code
        DOUBLE tax_precentage
    }
    tag_group {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        INTEGER binType
        VARCHAR_255 customer
        VARCHAR_255 issuerIdentificationNumber
        VARCHAR_255 issuerName
        VARCHAR_255 m2p
        VARCHAR_255 merchant
        VARCHAR_255 onUsMapping
        INTEGER priority
        VARCHAR_255 issuerBank
        VARCHAR_255 productCode
        VARCHAR_255 tenant
    }
    temp_kit {
        BIGINT id
        VARCHAR_255 kit_no
        LONGBLOB enc_card_no
        VARCHAR_255 encryptedHexCardNo
        JSON new_encrypted_card_no
        VARCHAR_255 new_encrypted_card_hash
    }
    temp_txn_mapping_table {
        BIGINT pkey
        VARCHAR_255 ext_txn_id
        INTEGER oldTxnType
        INTEGER newTxnType
    }
    tenant {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 business
        VARCHAR_255 creditDbVersion
        VARCHAR_255 dbVersion
        VARCHAR_255 dbpwd
        VARCHAR_255 dburl
        VARCHAR_255 dbuser
        VARCHAR_255 encryptionkey
        VARCHAR_255 keyIndex
        INTEGER maxPoolSize
        INTEGER minPoolSize
        BIT enabledEncryption
        BIT isCardEncryptionEnabled
    }
    tenant_logs {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 tenant
        TEXT_COLLATE__utf8mb4_unicode_ci_ message
        DATE forDate
        INTEGER tenantStatus
    }
    tenant_state_codes {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 cibil_state
        VARCHAR_255 state_code
        VARCHAR_255 tenant_state
    }
    time_bound_configurations {
        BIGINT pkey
        VARCHAR_50 config_type
        VARCHAR_50 config_table
        VARCHAR_100 config_subtype
        JSON config_value
        TIMESTAMP effective_start_date
        TIMESTAMP effective_end_date
        VARCHAR_20 status
        VARCHAR_255 reference_id
        TEXT description
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
    }
    token_card_holder_information {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 city
        VARCHAR_255 country_code
        VARCHAR_255 cvv2
        DATETIME expiry_date
        VARCHAR_255 high_value_customer
        VARCHAR_255 line1
        VARCHAR_255 line2
        VARCHAR_255 line3
        VARCHAR_255 name
        VARCHAR_255 postal_code
        VARCHAR_255 pan
        VARCHAR_255 risk_assessment_score
        VARCHAR_255 state
    }
    token_device_information {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 device_brand
        VARCHAR_255 device_id
        VARCHAR_255 device_id_type
        VARCHAR_255 device_ip
        VARCHAR_255 device_language_code
        VARCHAR_255 device_location
        VARCHAR_255 device_oem
        VARCHAR_255 device_model
        VARCHAR_255 device_name
        VARCHAR_255 device_number
        VARCHAR_255 device_type
        VARCHAR_255 device_source
        VARCHAR_255 os_build
        VARCHAR_255 os_type
        VARCHAR_255 os_version
        VARCHAR_255 token_protection_method
        VARCHAR_50 device_index
        VARCHAR_255 token_protection_mothod
    }
    token_events {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 action_code
        VARCHAR_255 api
        VARCHAR_255 corporate
        VARCHAR_255 event_type
        VARCHAR_1024 message
        VARCHAR_255 message_code
        VARCHAR_255 pan_reference_id
        VARCHAR_255 provider
        VARCHAR_255 tenant
        VARCHAR_255 token_reference_id
        VARCHAR_255 token_requestor_id
        VARCHAR_50 network
        VARCHAR_255 conversation_id
        VARCHAR_255 error_message
        VARCHAR_255 pan_source
        VARCHAR_255 wallet_id
        VARCHAR_50 stip_reason_code
        VARCHAR_50 correlation_id
        VARCHAR_255 frm_tran_id
    }
    token_merchants {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DATETIME TRIDAssignedDate
        VARCHAR_255 requesterId
        VARCHAR_255 requesterName
        VARCHAR_255 requesterType
        VARCHAR_255 requesterUrl
        VARCHAR_255 typeCode
        VARCHAR_255 typeName
    }
    token_risk_information {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 account_holder_name
        VARCHAR_255 account_to_device_binding_age
        VARCHAR_255 active_tokens_on_all_device_for_account
        VARCHAR_255 days_since_consumer_data_last_account_change
        VARCHAR_255 days_since_last_account_activity
        VARCHAR_255 device_bluetooth_mac
        VARCHAR_255 device_country
        VARCHAR_255 device_imei
        VARCHAR_255 device_lost_mode
        VARCHAR_255 device_serial_number
        VARCHAR_255 device_time_zone
        VARCHAR_255 device_time_zone_setting
        VARCHAR_255 device_with_active_tokens
        VARCHAR_255 distinct_card_holder_names
        VARCHAR_255 issuer_special_condition_codes
        VARCHAR_255 number_of_active_tokens
        VARCHAR_255 number_of_transactions_in_last_12months
        VARCHAR_255 os_id
        VARCHAR_255 provisioning_attempts_on_device_in_24hours
        VARCHAR_255 risk_assessment_score
        VARCHAR_255 sim_serial_no
        VARCHAR_255 suspended_cards_in_account
        VARCHAR_255 user_account_age
        VARCHAR_255 visa_token_decisioning
        VARCHAR_255 visa_token_score
        VARCHAR_255 wallet_account_age
        VARCHAR_255 wallet_account_country
        VARCHAR_255 wallet_account_holder_card_name_match
        VARCHAR_255 wallet_provider_account_score
        VARCHAR_255 wallet_provider_device_score
        VARCHAR_255 wallet_provider_pan_age
        VARCHAR_255 wallet_provider_reason_codes
        VARCHAR_255 wallet_provider_risk_assesment
        VARCHAR_255 wallet_provider_risk_assessment_version
    }
    token_rules {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        TINYINT deleted
        BIGINT version
        VARCHAR_100 module
        VARCHAR_100 rule_type
        VARCHAR_256 rule_namespace
        VARCHAR_512 rule_id
        VARCHAR_2000 rule_condition
        VARCHAR_2000 action
        INTEGER priority
        VARCHAR_1000 description
        TINYINT status
    }
    token_rules_whitelist {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        TINYINT deleted
        BIGINT version
        BIGINT rule_fkey
        VARCHAR_256 type
        VARCHAR_256 type_value
        DATETIME from_date
        DATETIME to_date
        VARCHAR_1000 description
        TINYINT status
    }
    token_transactions {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 activation_code
        VARCHAR_255 activation_code_attempts
        VARCHAR_255 activation_code_expiry
        VARCHAR_255 bound_device_index
        VARCHAR_255 cumulative_amount
        VARCHAR_255 device_on_txn
        VARCHAR_255 elapsed_time_to_live
        VARCHAR_255 last_updated
        VARCHAR_255 network
        BIGINT network_txn_pkey
        VARCHAR_255 no_of_activation_codes_used
        VARCHAR_255 no_of_active_tokens
        VARCHAR_255 no_of_inactive_tokens
        VARCHAR_255 no_of_suspended_tokens
        VARCHAR_255 no_of_txns
        VARCHAR_255 pan
        VARCHAR_255 pan_reference_id
        VARCHAR_255 token
        VARCHAR_255 token_assurance_level
        VARCHAR_255 token_authentication_amount
        VARCHAR_255 token_authentication_factorA
        VARCHAR_255 token_authentication_factorB
        VARCHAR_255 token_expiry
        VARCHAR_255 token_refernce_id
        VARCHAR_255 token_requestor_id
        VARCHAR_255 token_service_provider
        VARCHAR_255 token_status
        VARCHAR_255 token_type
        VARCHAR_255 token_user_application_type
        VARCHAR_255 token_user_identifier
        VARCHAR_255 total_inquiry_tokens
        VARCHAR_255 visa_token_decisioning
        VARCHAR_255 visa_token_score
        VARCHAR_50 kitNo
    }
    token_wallet {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 client_wallet_account_id
        VARCHAR_50 wallet_account_email_address_hash
        DATETIME token_status_update_date
        INTEGER token_no_of_active_tokens_pan
        INTEGER token_no_of_inactive_tokens_pan
        INTEGER token_no_of_suspended_tokens_pan
        VARCHAR_255 pan_reference_id
        VARCHAR_255 token
        DATETIME token_activation_date
        VARCHAR_255 token_assurance_level
        DATETIME token_deactivation_date
        DATETIME token_expiry_date
        VARCHAR_255 token_reference_id
        VARCHAR_255 token_requestor_id
        VARCHAR_255 token_status
        VARCHAR_255 token_type
        BIGINT kit_fkey
        BIGINT card_holder_info_fkey
        BIGINT device_info_fkey
        BIGINT risk_info_fkey
        VARCHAR_255 token_last_event_status
        VARCHAR_255 merchant_id
        VARCHAR_255 merchant_name
        VARCHAR_255 tr_name
    }
    transaction {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DOUBLE amount
        VARCHAR_255 bank_tid
        BIGINT combinedTxnRef
        VARCHAR_255 description
        VARCHAR_255 ext_txn_id
        DOUBLE fromWalletBalance
        VARCHAR_255 otherPartyBusiness
        VARCHAR_255 otherPartyId
        VARCHAR_255 otherPartyName
        DOUBLE toWalletBalance
        VARCHAR_255 transactionFees
        INTEGER tx_status
        BIGINT tx_ref
        INTEGER txnOrigin
        INTEGER txnType
        BIGINT from_wallet
        BIGINT terminal_id
        BIGINT to_wallet
        VARCHAR_255 beneficiary_id
        VARCHAR_255 beneficiary_name
        VARCHAR_255 fromTransactionFees
        VARCHAR_255 toTransactionFees
        VARCHAR_255 bill_ref_no
        VARCHAR_255 sor_txn_id
        VARCHAR_255 acquirer_id
        DOUBLE convertedAmount
        VARCHAR_255 kit_no
        VARCHAR_255 mcc
        VARCHAR_255 auth_code
        INTEGER network_type
        VARCHAR_255 rrn
        VARCHAR_255 stan
        VARCHAR_255 acquirer_country_code
        VARCHAR_255 limit_currency_code
        VARCHAR_255 transaction_currency_code
        BIGINT channel_fkey
        INTEGER sub_txn_type
        BIGINT wallet
        VARCHAR_255 original_txn_id
        VARCHAR_100 txn_sub_category
        DOUBLE conversionRate
        VARCHAR_50 entityId
        DOUBLE transactionAmount
        DATETIME transaction_date
        VARCHAR_255 transaction_currency_string_code
        TINYINT isPinPresent
        BIT fullyAuthenticated
        VARCHAR_255 wallet_currency_code
        VARCHAR_255 wallet_currency_string_code
        VARCHAR_100 ncmc_spend_date
    }
    transaction_category {
        INTEGER pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 txnCategory
        VARCHAR_255 txnType
    }
    transaction_external_network_response {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 action
        VARCHAR_255 actionCode
        VARCHAR_255 approvalCode
        VARCHAR_255 errorMessage
        VARCHAR_255 feeProgramIndicator
        VARCHAR_255 merchantCategoryCode
        VARCHAR_255 responseCode
        VARCHAR_255 retrivalReferenceNo
        VARCHAR_255 status
        VARCHAR_255 transactionIdentifier
        VARCHAR_255 transmissionDateTime
        VARCHAR_255 txnId
        BIGINT transaction_fkey
    }
    transaction_failed {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DOUBLE amount
        VARCHAR_255 bank_tid
        VARCHAR_255 bill_ref_no
        VARCHAR_255 channel
        BIGINT combinedTxnRef
        VARCHAR_255 description
        VARCHAR_255 errorDescription
        VARCHAR_255 ext_txn_id
        VARCHAR_255 fieldErrors
        VARCHAR_255 from_entity_id
        VARCHAR_255 merchantData
        VARCHAR_255 otherPartyBusiness
        VARCHAR_255 otherPartyId
        VARCHAR_255 otherPartyName
        VARCHAR_255 productId
        VARCHAR_255 senderCardNo
        DOUBLE tipAmount
        VARCHAR_255 to_entity_id
        VARCHAR_255 transactionFees
        INTEGER tx_status
        BIGINT tx_ref
        INTEGER txnOrigin
        INTEGER txnType
        INTEGER yapcode
        VARCHAR_50 kitNo
    }
    transaction_fee {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DOUBLE ceiling_amount
        DOUBLE fee_amount
        DOUBLE fee_percentage
        DOUBLE floor_amount
        INTEGER transaction_type
        BIGINT owner_fkey
    }
    transaction_split {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        INTEGER status
        BIGINT transaction_id
    }
    transaction_stage {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DOUBLE amount
        VARCHAR_255 business_id
        VARCHAR_255 business
        VARCHAR_255 business_type
        VARCHAR_255 description
        VARCHAR_255 ext_txn_id
        DOUBLE fromBalance
        VARCHAR_255 fromBusinessId
        VARCHAR_255 from_entity_id
        VARCHAR_255 fromName
        VARCHAR_255 from_prd_id
        VARCHAR_255 otp
        VARCHAR_255 product_id
        INTEGER stageType
        DOUBLE toBalance
        VARCHAR_255 toBusinessId
        VARCHAR_255 to_entity_id
        VARCHAR_255 toName
        INTEGER txn_origin
        INTEGER tx_status
        INTEGER txn_type
        BIGINT tx_ref
        BIGINT txn_id
        DOUBLE from_wallet_balance
        DOUBLE to_wallet_balance
        INTEGER txnType
        BIGINT from_wallet
        BIGINT to_wallet
        VARCHAR_50 beneficiary_ifsc
        VARCHAR_50 beneficiary_account_no
        VARCHAR_50 beneficiary_account_type
        VARCHAR_50 transaction_fees
    }
    transaction_type {
        BIGINT pkey
        BIT deleted
        VARCHAR_25 enum_value
        VARCHAR_200 transaction_type
        VARCHAR_200 description
        VARCHAR_255 creator
        DATETIME created
        VARCHAR_20 changer
        DATETIME changed
        BIGINT version
    }
    trip {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 cardNumber
        VARCHAR_255 corporate
        VARCHAR_255 driverId
        VARCHAR_255 driverName
        DATETIME endDate
        VARCHAR_255 fasTagNumber
        INTEGER food
        VARCHAR_255 fromPlace
        INTEGER fuel
        VARCHAR_255 mobileNumber
        VARCHAR_255 modelName
        INTEGER noOfWheels
        DATETIME startDate
        VARCHAR_255 toPlace
        INTEGER toll
        INTEGER total
        INTEGER tripStatus
        VARCHAR_255 truckNumber
        VARCHAR_255 vehicleNumber
    }
    txn_free_limit {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        INTEGER dailyFreeCount
        INTEGER monthlyFreeCount
        VARCHAR_255 productCode
        INTEGER totalFreeCount
        INTEGER transactionType
        INTEGER yearlyFreeCount
        BIGINT bin_fkey
        BIGINT fee_fkey
        BIGINT channel_fkey
        BIT onUs
        BIGINT entity_fkey
    }
    txntype_channel_limit {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DOUBLE dailyCount
        DOUBLE dailyLimit
        DOUBLE monthlyCount
        DOUBLE monthlyLimit
        DOUBLE quarterlyCount
        DOUBLE quarterlyLimit
        INTEGER txnType
        DOUBLE weeklyCount
        DOUBLE weeklyLimit
        DOUBLE yearlyCount
        DOUBLE yearlyLimit
        BIGINT channel_fkey
        DOUBLE maxTxnAmt
        DOUBLE minTxnAmt
        BIGINT customer_fkey
        BIGINT mcc
        INTEGER transactionUsageType
        BIGINT kit_fkey
    }
    upi_receive_request {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 addr
        VARCHAR_255 approvalNum
        VARCHAR_255 custRef
        VARCHAR_255 errCode
        VARCHAR_255 network_type
        VARCHAR_255 note
        VARCHAR_255 refId
        VARCHAR_255 regName
        VARCHAR_255 reqMsgId
        VARCHAR_255 respCode
        VARCHAR_255 result
        VARCHAR_255 settAmount
        VARCHAR_255 settCurrency
        VARCHAR_255 ts
        VARCHAR_255 txnid
        VARCHAR_255 type
        VARCHAR_255 custAddr
    }
    user_consents {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 corporate
        VARCHAR_255 entity_id
        INTEGER consents
        INTEGER consent_via
        BIT consent_status
        DATETIME consent_date
        DATETIME consent_active_till
        VARCHAR_255 field_name
        VARCHAR_255 field_value
    }
    user_functionality_block {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        BIT is_blocked
        INTEGER transaction_type
        BIGINT business_entity_fkey
    }
    virtualaccount_creation_register {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 bankId
        VARCHAR_255 accountNum
        VARCHAR_255 entityId
        VARCHAR_255 virtualAccNum
        VARCHAR_255 cifNum
        VARCHAR_255 status
        VARCHAR_255 corpId
        BIT corporateCredit
        VARCHAR_255 result
        VARCHAR_255 uniqTxnId
        VARCHAR_50 kitNo
        VARCHAR_150 customerName
        INTEGER retryCount
    }
    visa_authorization_message {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 accountIdentification1
        VARCHAR_255 accountIdentification2
        VARCHAR_255 acquiringCountryCode
        VARCHAR_255 acquiringInstitutionCode
        VARCHAR_255 additionalAmount
        VARCHAR_255 additionalResponseData
        VARCHAR_255 adviceReasonCode
        VARCHAR_255 authorizationIdResponse
        VARCHAR_255 cardAcceptorId
        VARCHAR_255 cardAcceptorNameLocation
        VARCHAR_255 cardAcceptorTerminalId
        VARCHAR_255 cardHolderBillingAmount
        VARCHAR_255 cardSeqNumber
        VARCHAR_255 cardholderBillingConversionRate
        VARCHAR_255 cardholderBillingCurrencyCode
        VARCHAR_255 conversionDate
        VARCHAR_255 dateLocalTransaction
        VARCHAR_255 dateTimeTransaction
        VARCHAR_255 expiryDate
        VARCHAR_255 feesAmount
        VARCHAR_255 forwardingInstitutionCode
        VARCHAR_255 mcc
        VARCHAR_255 mti
        VARCHAR_255 networkManagementCode
        VARCHAR_255 pan
        VARCHAR_255 pointOfServiceConditionCode
        VARCHAR_255 posDataCode
        VARCHAR_255 posEntryMode
        VARCHAR_255 processingCode
        VARCHAR_255 replacementAmount
        VARCHAR_255 responseCode
        VARCHAR_255 rrn
        VARCHAR_255 serviceConditionCode
        VARCHAR_255 settlementAmount
        VARCHAR_255 settlementConversionRate
        VARCHAR_255 settlementCurrencyCode
        VARCHAR_255 settlementDate
        VARCHAR_255 stan
        VARCHAR_255 timeLocalTransaction
        VARCHAR_255 transactionAmount
        VARCHAR_255 transactionCurrencyCode
        VARCHAR_255 transactionId
        INTEGER updated
        VARCHAR_255 kitNo
        VARCHAR_255 description
        VARCHAR_50 originalDataElement
        VARCHAR_100 authorizedAmount
        VARCHAR_100 encryptedHexCardNo
        VARCHAR_20 panSerialNumber
        TINYINT isCOF
        TINYINT isRecurring
        TINYINT isInstallPayment
        TINYINT isPinPresent
        TINYINT isPreStored
        TINYINT isMoto
        TINYINT cvv2Present
        TINYINT preValidated
        TINYINT dcc
        TINYINT international
        VARCHAR_10 eciIndicator
        TINYINT isTokenized
        VARCHAR_255 ecomAcsTranId
        TINYINT isAccountVerification
        TINYINT isPreAuth
        VARCHAR_256 encryptedVfcCardNumber
        VARCHAR_64 vfcRuleId
    }
    wallet {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DOUBLE balance
        BIT is_negative
        BIGINT business_entity_fkey
        BIGINT product_fkey
        BIGINT wallet_type_fkey
        DECIMAL_14__4 lien_balance
    }
    wallet_limit {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        DOUBLE dailyCredit
        DOUBLE dailyDebit
        DOUBLE monthlyCredit
        DOUBLE monthlyDebit
        DOUBLE quarterlyCredit
        DOUBLE quarterlyDebit
        DOUBLE weeklyCredit
        DOUBLE weeklyDebit
        DOUBLE yearlyCredit
        DOUBLE yearlyDebit
        BIGINT wallet_type
        BIGINT corporate
        BIGINT fallback
        INTEGER dailyCreditCount
        INTEGER dailyDebitCount
        INTEGER monthlyCreditCount
        INTEGER monthlyDebitCount
        INTEGER quarterlyCreditCount
        INTEGER quarterlyDebitCount
        INTEGER weeklyCreditCount
        INTEGER weeklyDebitCount
        INTEGER yearlyCreditCount
        INTEGER yearlyDebitCount
        DOUBLE debitMaxAmount
        DOUBLE walletMaxAmount
    }
    ysci_attempted_transaction {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 amount
        VARCHAR_255 apiName
        VARCHAR_255 description
        VARCHAR_255 kitNo
        VARCHAR_255 productCode
        VARCHAR_255 txnRefNo
    }
    ysci_auth_request {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 MCC
        VARCHAR_255 amount
        VARCHAR_255 businessAppID
        VARCHAR_255 channel
        VARCHAR_255 curCode
        VARCHAR_255 institutionCode
        VARCHAR_255 merchantId
        VARCHAR_255 merchantName
        VARCHAR_255 network
        VARCHAR_255 productCode
        VARCHAR_255 proxyCardNo
        INTEGER requestStatus
        VARCHAR_255 retrievalRefNo
        VARCHAR_255 senderAccountNO
        VARCHAR_255 senderAddress
        VARCHAR_255 senderCity
        VARCHAR_255 senderContryCode
        VARCHAR_255 senderName
        VARCHAR_255 senderStateCode
        VARCHAR_255 sourceFundCode
        VARCHAR_255 systemTraceAuditNumber
        VARCHAR_255 terminalID
        VARCHAR_255 traceNo
        VARCHAR_255 transactionAmount
        VARCHAR_255 transactionCurrency
        VARCHAR_255 transactionType
        VARCHAR_255 trasactionCurrency
        VARCHAR_255 txnRefNo
        VARCHAR_255 authID
        VARCHAR_255 txnID
        VARCHAR_255 additionalInfo
        VARCHAR_255 additionalMessage
        VARCHAR_255 participationID
        VARCHAR_255 receiverAccountNo
        VARCHAR_255 receiverCity
        VARCHAR_255 receiverCountry
        VARCHAR_255 receiverCountryOfBirth
        VARCHAR_255 receiverDateOfBirth
        VARCHAR_255 receiverFirstName
        VARCHAR_255 receiverIDCountryCode
        VARCHAR_255 receiverIDExpiryDate
        VARCHAR_255 receiverIDNo
        VARCHAR_255 receiverIDType
        VARCHAR_255 receiverLastName
        VARCHAR_255 receiverMiddleName
        VARCHAR_255 receiverNationality
        VARCHAR_255 receiverPhoneNo
        VARCHAR_255 receiverPostalCode
        VARCHAR_255 receiverStateCode
        VARCHAR_255 receiverStreetAddress
        VARCHAR_255 senderCountry
        VARCHAR_255 senderCountryOfBirth
        VARCHAR_255 senderDateOfBirth
        VARCHAR_255 senderFirstName
        VARCHAR_255 senderID
        VARCHAR_255 senderIDCountryCode
        VARCHAR_255 senderIDExpiryDate
        VARCHAR_255 senderIDNo
        VARCHAR_255 senderIDType
        VARCHAR_255 senderLastName
        VARCHAR_255 senderMiddleName
        VARCHAR_255 senderNationality
        VARCHAR_255 senderPhoneNo
        VARCHAR_255 senderPostalCode
        VARCHAR_255 senderStreetAddress
        VARCHAR_255 txnPurpose
        VARCHAR_255 uniqueRefNo
        VARCHAR_255 uniqueTxnRef
    }
    ysci_imps_request {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 benAccNo
        VARCHAR_255 benAccType
        VARCHAR_255 benIFSCCode
        VARCHAR_255 benName
        VARCHAR_255 channel
        VARCHAR_255 currency
        VARCHAR_255 productCode
        VARCHAR_255 refText1
        VARCHAR_255 refText2
        VARCHAR_255 refText3
        VARCHAR_255 remAccNo
        VARCHAR_255 remMobileNo
        VARCHAR_255 remName
        VARCHAR_255 remProxyCardNo
        VARCHAR_255 remarks
        INTEGER status
        VARCHAR_255 transactionRefNumber
        VARCHAR_255 transferAmount
        VARCHAR_255 txnDateTime
    }
    ysci_reversal_request {
        BIGINT pkey
        DATETIME changed
        VARCHAR_255 changer
        DATETIME created
        VARCHAR_255 creator
        BIT deleted
        BIGINT version
        VARCHAR_255 MCC
        VARCHAR_255 amount
        VARCHAR_255 businessAppID
        VARCHAR_255 channel
        VARCHAR_255 curCode
        VARCHAR_255 institutionCode
        VARCHAR_255 merchantID
        VARCHAR_255 merchantName
        VARCHAR_255 network
        VARCHAR_255 productCode
        VARCHAR_255 productId
        VARCHAR_255 proxyCardNo
        VARCHAR_255 retrievalRefNo
        VARCHAR_255 senderAccountNo
        VARCHAR_255 senderName
        VARCHAR_255 senderRefNo
        INTEGER status
        VARCHAR_255 terminalID
        VARCHAR_255 traceNo
        VARCHAR_255 transactionAmount
        VARCHAR_255 transactionCurrency
        VARCHAR_255 transactionType
        VARCHAR_255 txnRefNo
        VARCHAR_255 authID
        VARCHAR_255 txnID
        VARCHAR_255 additionalInfo
        VARCHAR_255 additionalMessage
        VARCHAR_255 participationID
        VARCHAR_255 receiverAccountNo
        VARCHAR_255 receiverCity
        VARCHAR_255 receiverCountry
        VARCHAR_255 receiverCountryOfBirth
        VARCHAR_255 receiverDateOfBirth
        VARCHAR_255 receiverFirstName
        VARCHAR_255 receiverIDCountryCode
        VARCHAR_255 receiverIDExpiryDate
        VARCHAR_255 receiverIDNo
        VARCHAR_255 receiverIDType
        VARCHAR_255 receiverLastName
        VARCHAR_255 receiverMiddleName
        VARCHAR_255 receiverNationality
        VARCHAR_255 receiverPhoneNo
        VARCHAR_255 receiverPostalCode
        VARCHAR_255 receiverStateCode
        VARCHAR_255 receiverStreetAddress
        VARCHAR_255 senderAddress
        VARCHAR_255 senderCity
        VARCHAR_255 senderCountry
        VARCHAR_255 senderCountryOfBirth
        VARCHAR_255 senderDateOfBirth
        VARCHAR_255 senderFirstName
        VARCHAR_255 senderID
        VARCHAR_255 senderIDCountryCode
        VARCHAR_255 senderIDExpiryDate
        VARCHAR_255 senderIDNo
        VARCHAR_255 senderIDType
        VARCHAR_255 senderLastName
        VARCHAR_255 senderMiddleName
        VARCHAR_255 senderNationality
        VARCHAR_255 senderPhoneNo
        VARCHAR_255 senderPostalCode
        VARCHAR_255 senderStateCode
        VARCHAR_255 senderStreetAddress
        VARCHAR_255 sourceFundCode
        VARCHAR_255 txnPurpose
        VARCHAR_255 uniqueRefNo
        VARCHAR_255 uniqueTxnRef
    }
    CreateLoanPendingReq_transactions ||--o{ create_loan_pending_requests : fk
    Recharge_Req_RechargeTxn_Response ||--o{ RechargeTxn_Response : fk
    Recharge_Req_RechargeTxn_Response ||--o{ Recharge_Req : fk
    TagThreshold ||--o{ branch : fk
    address_customer ||--o{ business_entity : fk
    asset_revolver_classification ||--o{ revolver_category : fk
    auth_initiate_reponse ||--o{ auth_initiate_request : fk
    auto_sweepin_config ||--o{ business_entity : fk
    bin_group ||--o{ emv_card_type : fk
    bin_group ||--o{ product : fk
    bin_group ||--o{ security_key : fk
    bucket_customer_mapping ||--o{ buckets : fk
    bucket_customer_mapping_AUD ||--o{ REVINFO : fk
    buckets ||--o{ card_type : fk
    business_account ||--o{ account_provider : fk
    business_account ||--o{ business_entity : fk
    business_account_business_account_detail ||--o{ business_account : fk
    business_account_business_account_detail ||--o{ business_account_detail : fk
    business_custom_field ||--o{ business_entity : fk
    business_document ||--o{ business_entity : fk
    business_entity ||--o{ branch : fk
    business_entity ||--o{ business_entity : fk
    business_entity ||--o{ business_kit_mapping : fk
    business_entity ||--o{ customer_entity_mapping : fk
    business_entity ||--o{ product : fk
    business_flow ||--o{ business_entity : fk
    business_kit_mapping ||--o{ business_entity : fk
    card_acceptor ||--o{ address : fk
    card_art_details ||--o{ kit : fk
    card_request ||--o{ business_entity : fk
    card_verification_request ||--o{ address_verification_results : fk
    card_verification_request ||--o{ card_acceptor : fk
    cardtype_sublimit_mapping ||--o{ card_type : fk
    channel ||--o{ product : fk
    corporate_channel ||--o{ business_entity : fk
    corporate_channel ||--o{ channel : fk
    corporate_cust_mapping ||--o{ business_entity : fk
    corporate_rule ||--o{ corporate_rule : fk
    corporate_rule ||--o{ network_restricted_fields : fk
    corporate_rule ||--o{ rule_group : fk
    credit_product_config ||--o{ business_entity : fk
    csp_request ||--o{ business_entity : fk
    ctp_customer ||--o{ business_entity : fk
    ctp_payment ||--o{ ctp_customer : fk
    ctp_payment ||--o{ kit : fk
    cust_profile ||--o{ business_entity : fk
    customer_bt_limit ||--o{ business_entity : fk
    customer_credit ||--o{ business_entity : fk
    customer_credit ||--o{ card_type : fk
    customer_income_category ||--o{ company_info : fk
    customer_parameters ||--o{ business_entity : fk
    entity_config_override ||--o{ business_entity : fk
    entity_limit ||--o{ business_entity : fk
    exceptional_list ||--o{ kit : fk
    fee_cardtype_mapping ||--o{ card_type : fk
    fee_cardtype_mapping ||--o{ fee_event_mapping : fk
    fee_cardtype_mapping ||--o{ fee_master_config : fk
    fee_group_mapping ||--o{ fee_event_mapping : fk
    fee_group_mapping ||--o{ fee_master_config : fk
    fee_limit ||--o{ fee : fk
    fee_transaction ||--o{ wallet : fk
    fee_waiver_log ||--o{ business_entity : fk
    fee_waiver_log ||--o{ dynamic_fee_config : fk
    forex_exchange_config_exch_house ||--o{ channel : fk
    forex_transaction ||--o{ transaction : fk
    funds_request ||--o{ transaction_split : fk
    fx_customer_data ||--o{ business_entity : fk
    fx_deal_booking_archive ||--o{ fx_dealbooking : fk
    html_template_config ||--o{ card_type : fk
    international_preference ||--o{ business_entity : fk
    international_preference ||--o{ kit : fk
    kit ||--o{ account_provider : fk
    kit ||--o{ branch : fk
    kit ||--o{ business_entity : fk
    kit ||--o{ business_kit_mapping : fk
    kit ||--o{ emv_card_type : fk
    kit ||--o{ wallet : fk
    kit_details ||--o{ kit : fk
    kit_holder ||--o{ business_entity : fk
    kyc_details ||--o{ business_entity : fk
    limit_utilised ||--o{ business_entity : fk
    limit_utilised ||--o{ transaction : fk
    limit_utilised_AUD ||--o{ business_entity : fk
    limit_utilised_AUD ||--o{ transaction : fk
    loan_book ||--o{ business_entity : fk
    loan_book_aud ||--o{ REVINFO : fk
    loan_emi ||--o{ loan_book : fk
    loan_pre_closure_reqs ||--o{ business_entity : fk
    loan_pre_closure_reqs ||--o{ loan_book : fk
    loan_reschedule_reqs ||--o{ business_entity : fk
    loan_reschedule_reqs ||--o{ loan_book : fk
    loan_statement_mapping ||--o{ business_entity : fk
    loan_transaction_mapping ||--o{ statement_transactions : fk
    loan_txn_mapping ||--o{ loan_book : fk
    loan_txn_mapping ||--o{ statement_transactions : fk
    mastercard_send_res ||--o{ mastercard_send_req : fk
    mcc_product_mapping ||--o{ business_entity : fk
    mcc_product_mapping ||--o{ product : fk
    mcc_to_fee ||--o{ fee : fk
    mcc_to_fee ||--o{ merchant_category_code : fk
    membership_fee_tracker ||--o{ business_entity : fk
    moratorium ||--o{ business_entity : fk
    mvisa_transaction_req ||--o{ card_acceptor : fk
    mvisa_transaction_req ||--o{ point_of_service : fk
    mvisa_transaction_req ||--o{ push_txn_id : fk
    mvisa_transaction_response ||--o{ card_acceptor : fk
    mvisa_transaction_response ||--o{ mvisa_transaction_req : fk
    mvisa_transaction_response ||--o{ push_txn_id : fk
    ncmc_autopay_mandate ||--o{ business_entity : fk
    notify_auth_status ||--o{ business_entity : fk
    outstanding_details_trail ||--o{ REVINFO : fk
    password_kit_mapping ||--o{ kit : fk
    physical_statement_request ||--o{ business_entity : fk
    physical_statement_request ||--o{ statement_customer_mapping : fk
    pin_attempt_entry ||--o{ kit : fk
    preferences ||--o{ business_entity : fk
    preferences ||--o{ kit : fk
    product ||--o{ business_entity : fk
    push_transaction_request ||--o{ card_acceptor : fk
    push_transaction_response ||--o{ push_transaction_request : fk
    registration_attempted ||--o{ business_entity : fk
    repayment_reversal_trial ||--o{ business_entity : fk
    repayment_reversal_trial ||--o{ statement_transactions : fk
    revolver_customer_mapping ||--o{ revolver_category : fk
    rule ||--o{ channel : fk
    rule_bucket_mapping ||--o{ buckets : fk
    rule_bucket_mapping ||--o{ business_entity : fk
    rule_bucket_mapping ||--o{ credit_rule_configuration : fk
    rule_business_mapping ||--o{ rule_configuration : fk
    rule_grouping ||--o{ rule_group : fk
    rule_grouping ||--o{ rule_values : fk
    rule_rewards_mapping ||--o{ business_entity : fk
    rule_rewards_mapping ||--o{ card_type : fk
    rule_rewards_mapping ||--o{ credit_rule_configuration : fk
    rupay_issuer_request ||--o{ rupay_billing_details : fk
    rupay_issuer_request ||--o{ rupay_pos_data : fk
    rupay_issuer_response ||--o{ rupay_issuer_request : fk
    spend_report ||--o{ business_entity : fk
    spend_report ||--o{ statement_customer_mapping : fk
    stage_pg_transaction ||--o{ Pg_Response : fk
    stage_pg_transaction ||--o{ business_entity : fk
    statement_apportionment_history ||--o{ statement_customer_mapping : fk
    statement_transactions ||--o{ statement_customer_mapping : fk
    statement_transactions_AUD ||--o{ business_entity : fk
    statement_transactions_AUD ||--o{ statement_customer_mapping : fk
    sub_limit ||--o{ buckets : fk
    token_rules_whitelist ||--o{ token_rules : fk
    token_wallet ||--o{ kit : fk
    token_wallet ||--o{ token_card_holder_information : fk
    token_wallet ||--o{ token_device_information : fk
    token_wallet ||--o{ token_risk_information : fk
    transaction ||--o{ business_entity : fk
    transaction ||--o{ wallet : fk
    transaction_external_network_response ||--o{ transaction : fk
    transaction_fee ||--o{ business_entity : fk
    txn_free_limit ||--o{ bin_group : fk
    txn_free_limit ||--o{ channel : fk
    txn_free_limit ||--o{ fee : fk
    txntype_channel_limit ||--o{ channel : fk
    txntype_channel_limit ||--o{ kit : fk
    user_functionality_block ||--o{ business_entity : fk
    wallet ||--o{ business_entity : fk
    wallet ||--o{ channel : fk
    wallet ||--o{ product : fk
    wallet_limit ||--o{ business_entity : fk
    wallet_limit ||--o{ channel : fk
```