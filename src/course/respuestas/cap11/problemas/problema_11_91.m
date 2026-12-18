function problema_11_91()
  % Problema 11.91 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): fp de un motor y su corrección.
  % fp = P/(Vrms Irms); Q = √(S² − P²); C = Q/(ωVrms²).
  S_modulo = 220 * 15;   % VA
  Q = sqrt(S_modulo^2 - 2700^2);
  printf('fp = %.6g\n', 2700 / S_modulo);
  printf('C = %.6g F\n', Q / (2 * pi * 60 * 220^2));
end
