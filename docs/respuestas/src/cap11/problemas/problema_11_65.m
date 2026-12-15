function problema_11_65()
  % Problema 11.65 (Alexander y Sadiku, 3.ª ed., sección 11.7): potencia de la carga de un seguidor.
  % Vb = Vs/(1 + jωRC); el seguidor la copia; P = |Vb|²/50 kΩ (eficaz).
  omega = 1e4; R = 100e3; C = 1e-9;
  Vs = 4 / sqrt(2);                    % V rms
  Vb = Vs / (1 + 1i * omega * R * C);  % el seguidor la copia
  printf('P 50 kΩ = %.6g W\n', abs(Vb)^2 / 50e3);
end
