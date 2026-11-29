<?php
    header("Content-type: text/vnd.wap.wml; charset=utf-8");
    header("Cache-Control: no-cache");
    echo "<?xml version=\"1.0\" encoding=\"UTF-8\"?>";

	date_default_timezone_set("UTC");
	$today = date("D M j G:i:s T Y");

    $copyright = "<p align='center' mode='wrap'>&#169; ". date("Y") ." Renaud G.</p>";

	$curl = curl_init();
	curl_setopt($curl, CURLOPT_URL, 'https://api.coingecko.com/api/v3/simple/price?ids=bitcoin%2Cethereum&vs_currencies=usd%2Ceur');
	curl_setopt($curl, CURLOPT_RETURNTRANSFER, true);
	curl_setopt($curl, CURLOPT_TIMEOUT, 5);
	$response = curl_exec($curl);
	$data = is_string($response) ? json_decode($response, true) : null;

	// Only print numbers: an error payload or rate limit shows "n/a".
	function price($data, $coin, $cur) {
		$v = $data[$coin][$cur] ?? null;
		return is_numeric($v) ? $v : 'n/a';
	}
?>

<!DOCTYPE wml PUBLIC "-//WAPFORUM//DTD WML 1.1//EN" "http://www.wapforum.org/DTD/wml_1.1.xml">

<wml>
    <card id="crypto" title="BTC &amp; ETH">
        <do name='main' type='prev' label="Home">
            <go href="index.php"/>
        </do>
        <do name='iss' type='options' label="People in space">
            <go href="iss.php"/>
        </do>
        <p mode="wrap"><?php echo $today; ?><br/></p>
<?php if (!isset($data['bitcoin'], $data['ethereum'])) { ?>
        <p mode="wrap">Service unavailable.<br/></p>
<?php } ?>

        <p align="center">
            <br/><img src="images/btc.wbmp" width="96" height="37" alt="btc-logo"/><br/>
        </p>
        <p mode="wrap"><i>BTC</i> : <b><?php echo price($data, 'bitcoin', 'usd'); ?></b> USD<br/></p>
        <p mode="wrap"><i>BTC</i> : <b><?php echo price($data, 'bitcoin', 'eur'); ?></b> EUR<br/></p>

        <p align="center">
            <img src="images/eth.wbmp" width="96" height="32" alt="eth-logo"/><br/>
        </p>
        <p mode="wrap"><i>ETH</i> : <b><?php echo price($data, 'ethereum', 'usd'); ?></b> USD<br/></p>
        <p mode="wrap"><i>ETH</i> : <b><?php echo price($data, 'ethereum', 'eur'); ?></b> EUR<br/></p>

        <p>
            <br/><a href='index.php'>Home</a><br/>
            <a href='iss.php'>People in space</a><br/>
        </p>

        <?php echo $copyright; ?>
    </card>
</wml>
