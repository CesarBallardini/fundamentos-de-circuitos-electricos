function problema_11_11()
  % Problema 11.11 (Alexander y Sadiku, 3.ª ed., sección 11.2): potencia en un RC paralelo recorrido por una corriente.
  % P = ½Im² Re(Zab), con Zab = R || (1/jωC).
  R = 1e4; C = 200e-9; omega = 377; Im = 2e-3;   % Ω, F, rad/s, A (pico)
  Zab = 1 / (1 / R + 1i * omega * C);
  printf('P = %.6g W\n', 0.5 * Im^2 * real(Zab));
end
