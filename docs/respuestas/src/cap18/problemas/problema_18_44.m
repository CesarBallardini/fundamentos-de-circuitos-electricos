function problema_18_44()
  % Problema 18.44 (Alexander y Sadiku, 3.ª ed., sección 18.4): pulso de 10 V sobre un RL, con Thévenin.
  % Pulso de 10 V entre 0 y 2 s; 2 Ω en serie hacia 2 Ω en paralelo con 1 H; vo es la del inductor.
  % Planteo: Thévenin: Vth = Vs/2, Rth = 1 Ω; Vo = Vth·jω/(1 + jω) con Vs = 10(1 − e^(−j2ω))/jω, así que Vo = 5(1 −
  % e^(−j2ω))/(1 + jω).
  R1 = 2; R2 = 2; L = 1;    % Ω, Ω, H
  V = 10;                   % V, altura del pulso (0 < t < 2 s)
  Vth = V * R2 / (R1 + R2); % Thévenin visto desde el inductor
  Rth = R1 * R2 / (R1 + R2);
  tau = L / Rth;            % s
  vo = @(t) Vth * exp(-t / tau) .* (t >= 0) - Vth * exp(-(t - 2) / tau) .* (t >= 2);
  printf('vo(1 s) = %.6g V\n', vo(1));
  printf('vo(t) = %s V\n', '$5e^{-t}u(t) - 5e^{-(t - 2)}u(t - 2)$');
end
