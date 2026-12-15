function problema_18_65()
  % Problema 18.65 (Alexander y Sadiku, 3.ª ed., sección 18.7): razón de Nyquist de una voz.
  % Voz con componente máxima de 3.4 kHz.
  % Planteo: fs mínima = 2W = 2·3.4 kHz.
  W = 3.4e3;   % Hz, componente máxima de la voz
  printf('tasa de Nyquist = %.6g Hz\n', 2 * W);
end
