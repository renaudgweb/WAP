<?php
    header("Content-type: text/vnd.wap.wml; charset=utf-8");
    header("Cache-Control: no-cache");
    echo "<?xml version=\"1.0\" encoding=\"UTF-8\"?>";

	date_default_timezone_set("UTC");
	$today = date("D M j Y");

    $copyright = "<p align='center' mode='wrap'>&#169; ". date("Y") ." Renaud G.</p>";

	// Escape for XML, then double "$" (WML variable marker).
	function wml($s) {
		return str_replace('$', '$$', htmlspecialchars((string) $s, ENT_XML1 | ENT_QUOTES, 'UTF-8'));
	}

	$curl = curl_init();
	curl_setopt($curl, CURLOPT_URL, 'http://api.open-notify.org/astros.json');
	curl_setopt($curl, CURLOPT_RETURNTRANSFER, true);
	curl_setopt($curl, CURLOPT_TIMEOUT, 5);
	$response = curl_exec($curl);
	$data = is_string($response) ? json_decode($response, true) : null;
	$astronauts = is_array($data['people'] ?? null) ? $data['people'] : null;
?>

<!DOCTYPE wml PUBLIC "-//WAPFORUM//DTD WML 1.1//EN" "http://www.wapforum.org/DTD/wml_1.1.xml">

<wml>
    <card id="iss" title="People in space">
        <do name='main' type='prev' label="Home">
            <go href="index.php"/>
        </do>
        <do name='crypto' type='options' label="Cryptos">
            <go href="cryptos.php"/>
        </do>
        <p mode="wrap"><?php echo $today; ?><br/></p>

        <p align="center">
            <br/><img src="images/iss.wbmp" width="95" height="30" alt="iss-logo"/><br/>
        </p>
        <?php
            if ($astronauts === null) {
                echo "<p mode='wrap'>Service unavailable.<br/></p>";
            } else {
                echo "<p mode='wrap'>There are <b>". count($astronauts) ."</b> astronauts in space.<br/></p>";
                echo "<p mode='wrap'>";
                foreach ($astronauts as $astronaut) {
                    echo wml($astronaut['name'] ?? '?') ." (<i>". wml($astronaut['craft'] ?? '?') ."</i>)<br/>";
                }
                echo "</p>";
            }
        ?>

        <p>
            <br/><a href='index.php'>Home</a><br/>
            <a href='cryptos.php'>Cryptos prices</a><br/>
        </p>

        <?php echo $copyright; ?>
    </card>
</wml>
