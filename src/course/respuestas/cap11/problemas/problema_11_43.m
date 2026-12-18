function problema_11_43()
  % Problema 11.43 (Alexander y Sadiku, 3.ª ed., sección 11.6): valor eficaz de una tensión con armónicas.
  % Vrms² = 5² + 3²/2 + 1²/2; P = Vrms²/R.
  Vrms = sqrt(5^2 + 3^2 / 2 + 1^2 / 2);
  printf('a) Vrms = %.6g V\n', Vrms);
  printf('b) P = %.6g W\n', Vrms^2 / 10);
end
