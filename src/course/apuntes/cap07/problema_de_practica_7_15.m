function problema_de_practica_7_15()
  % Problema de práctica 7.15 (Alexander y Sadiku, 3.ª ed., sección 7.7, p. 287): un integrador con pérdidas.
  % Figura 7.58: 4 mV y 10 kΩ por un interruptor a la entrada inversora; 100 kΩ ∥ 1 µF (v) hasta la salida vo.
  % Respuesta del libro: v = 40(1 − e^(−10t)) mV, vo = 40(e^(−10t) − 1) mV.
  vs = 4; R1 = 10e3; Rf = 100e3; C = 1e-6;   % vs en mV
  vo_inf = -Rf / R1 * vs;
  tau = Rf * C;
  vo = vo_inf * (1 - exp(-0.1 / tau));
  printf('vo(∞) = %.6g mV\n', vo_inf);
  printf('τ = %.6g s\n', tau);
  printf('v(0.1 s) = %.6g mV\n', -vo);
  printf('vo(0.1 s) = %.6g mV\n', vo);
end
