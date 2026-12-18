function problema_5_85()
  % Problema 5.85 (Alexander y Sadiku, 3.ª ed., sección 5.10): la realimentación que da 10 mW en la carga.
  % vo^2/10k = 10 mW da vo = 10 V; 1 + R/40k = vo/2.
  vo = sqrt(10e-3 * 1e4);   % vo²/10k = 10 mW
  printf('R = %.6g kΩ\n', ((vo / 2.0 - 1) * 4e4) * 1e-3);
end
