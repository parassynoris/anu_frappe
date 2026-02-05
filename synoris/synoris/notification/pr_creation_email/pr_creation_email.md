<p><!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
  <title>ANU Notification: PO Number {{ doc.name }}</title>
</head></p>

<p><body style="margin:0;padding:0;background:#f5f5f5;font-family:Arial, Helvetica, sans-serif;"></p>

<table width="100%" cellpadding="0" cellspacing="0" style="background:#f5f5f5;padding:20px 0;">
  <tr>
    <td align="center">

      <!-- MAIN CONTAINER -->
      <table width="700" cellpadding="0" cellspacing="0" style="background:#ffffff;border:1px solid #ddd;">

        <!-- HEADER -->
        <tr>
          <td style="padding:15px 20px;border-bottom:2px solid #f2a900;">
            <b style="font-size:14px;color:#333;">
              ANU Notification: PR Number : {{ doc.name }}
            </b>
          </td>
        </tr>

        <!-- MESSAGE -->
        <tr>
          <td style="padding:20px;font-size:13px;color:#333;">
            <p>Dear Sir/Madam,</p>
            <p><b>Your new Procurement Requisitiont has been raised.</b></p>
          </td>
        </tr>

        <!-- SUMMARY ICON SECTION -->
        <tr>
          <td style="padding:10px 20px;">
            <table width="100%" cellpadding="0" cellspacing="0">
              <tr align="center" style="font-size:12px;color:#555;">

                <td width="33%">
                  <b>Solution Name</b><br>
                  Procurement and Inventory
                </td>

                <td width="33%">
                  <b>Transaction Date</b><br>
                  {{ doc.transaction_date }}
                </td>

                <td width="33%">
                  <b>Entity Name</b><br>
                  Procurement Requisition
                </td>

              </tr>
            </table>
          </td>
        </tr>

        <!-- PO DETAILS -->
        <tr>
          <td style="padding:20px;">
            <table width="100%" cellpadding="6" cellspacing="0" style="border:1px solid #ccc;font-size:12px;color:#333;">

              <tr style="background:#f7f7f7;">
                <td colspan="2"><b>Procurement Requisition Details</b></td>
              </tr>

              <tr>
                <td width="50%">
                  <b>PO Number:</b> {{ doc.name }}
                </td>
                <td width="50%">
                  <b>Vendor Name:</b> {{ doc.supplier_name }}
                </td>
              </tr>

              <tr>
                <td>
                  <b>Version Number:</b> NOT APPLICABLE
                </td>
                <td>
                  <b>Source Site:</b> Anant National University
                </td>
              </tr>

              <tr>
                <td>
                  <b>Delivery Site:</b> Anant National University
                </td>
                <td>
                  <b>Before Date:</b> NA
                </td>
              </tr>i

              <tr>
                <td>
                  <b>After Date:</b> NA
                </td>
                <td>
                  <b>PO Amount:</b> {{ doc.grand_total }}
                </td>
              </tr>

              <tr>
                <td>
                  <b>WF Status:</b> {{ doc.workflow_state or "New" }}
                </td>
                <td></td>
              </tr>

            </table>

            <p style="margin-top:10px;font-size:12px;">
              For Preconfigured report :
              <a href="{{ report_url }}" style="color:#7a1fa2;">Click here</a>
            </p>
          </td>
        </tr>

        <!-- NOTE -->
        <tr>
          <td style="padding:15px 20px;font-size:11px;color:#b36b00;">
            <b>Note :</b> Please ensure you have the individual's explicit consent before entering his or her personal data.
            This consent is required for the collection and use of personal data for identified purposes.
          </td>
        </tr>

        <!-- UNSUBSCRIBE -->
        <tr>
          <td style="padding:10px 20px;font-size:11px;color:#555;">
            <a href="{{ unsubscribe_all_url }}">Unsubscribe - All Purchase Order Notifications</a>
            &nbsp;or&nbsp;
            <a href="{{ unsubscribe_single_url }}">Unsubscribe - Only Purchase Order Message</a>
          </td>
        </tr>

        <!-- FOOTER -->
        <tr>
          <td style="padding:15px 20px;border-top:1px solid #ddd;font-size:11px;color:#555;">
            <b>To Contact an ANU representative</b><br>
            Call: 1800 209 6030 (Toll free) |
            Email: purchase@anu.edu.in |
            SMS: "" to  |
            Website:
          </td>
        </tr>

        <!-- POWERED BY -->
        <tr>
          <td align="right" style="padding:10px 20px;font-size:11px;color:#777;">
            Powered by <b>ANU</b>
          </td>
        </tr>

      </table>
      <!-- END MAIN CONTAINER -->

    </td>
  </tr>
</table>

<p></body>
</html></p>
