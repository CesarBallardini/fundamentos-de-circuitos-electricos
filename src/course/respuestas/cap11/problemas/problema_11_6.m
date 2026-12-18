function problema_11_6()
  % Problema 11.6 (Alexander y Sadiku, 3.ª ed., sección 11.2): potencia del resistor de 50 Ω.
  % LCK en a: Is = Va/Z1 + (Va − 20 Va/Z1)/Z2; ix = Va/Z1; P = ½|ix|²·50.
  Is = 6; omega = 1000;                  % A (pico), rad/s
  Z1 = 50 + 1 / (1i * omega * 40e-6);    % rama de 50 Ω y 40 µF
  Z2 = 10 + 1i * omega * 20e-3;          % rama de 20 mH y 10 Ω
  Va = Is / (1 / Z1 + (1 - 20 / Z1) / Z2);
  ix = Va / Z1;
  printf('P 50 Ω = %.6g W\n', 0.5 * abs(ix)^2 * 50);
end
