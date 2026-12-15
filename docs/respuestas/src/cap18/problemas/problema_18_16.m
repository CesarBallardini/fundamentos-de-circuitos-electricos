function problema_18_16()
  % Problema 18.16 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): transformadas por dualidad.
  % a) f = 4/t²; b) g = 8/(4 + t²).
  % Planteo: Dualidad: e^(−a|t|) ⇔ 2a/(a² + ω²) da 2a/(a² + t²) ⇔ 2πe^(−a|ω|), con a = 2; y |t| ⇔ −2/ω² da 1/t² ⇔
  % −π|ω| (también: 1/t² = −d(1/t)/dt y 1/t ⇔ −jπ sgn ω).
  % Las respuestas son expresiones; el programa las escribe como texto.
  printf('a) F(ω) = %s\n', '$-4\pi\lvert\omega\rvert$');
  printf('b) G(ω) = %s\n', '$4\pi e^{-2\lvert\omega\rvert}$');
end
