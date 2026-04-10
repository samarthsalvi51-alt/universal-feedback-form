const express = require("express");
const router = express.Router();
const nodemailer = require("nodemailer");

// POST /api/feedback
router.post("/", async (req, res) => {
  const { name, email, message } = req.body;

  // ✅ Better validation (only message required)
  if (!message) {
    return res.status(400).json({
      success: false,
      message: "Message is required",
    });
  }

  try {
    const transporter = nodemailer.createTransport({
      service: "gmail", // ✅ simpler & stable
      auth: {
        user: process.env.EMAIL_USER,
        pass: process.env.EMAIL_PASS,
      },
      tls: {
        rejectUnauthorized: false,
      },
    });

    const mailOptions = {
      from: `"Feedback Form" <${process.env.EMAIL_USER}>`, // ✅ better format
      to: process.env.EMAIL_USER,
      subject: "New Feedback Received",
      text: `
Name: ${name || "Not provided"}
Email: ${email || "Not provided"}
Message: ${message}
      `,
    };

    await transporter.sendMail(mailOptions);

    // ✅ Proper success response
    return res.status(200).json({
      success: true,
      message: "Feedback sent successfully!",
    });

  } catch (error) {
    console.error("Error sending email:", error);

    return res.status(500).json({
      success: false,
      message: "Failed to send feedback",
    });
  }
});

module.exports = router;