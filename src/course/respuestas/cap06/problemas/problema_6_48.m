function problema_6_48()
  % Problema 6.48 (Alexander y Sadiku, 3.ª ed., sección 6.4): corriente y tensión en cd.
  % Figura 6.71 en cd: 5 mA sobre 30 kOhm || 20 kOhm; i es la corriente del de 20 kOhm.
  v = 5e-3 * (30e3 * 20e3 / (30e3 + 20e3));   % V
  printf('i = %.6g mA\n', v / 20e3 * 1e3);
  printf('v = %.6g V\n', v);
end
