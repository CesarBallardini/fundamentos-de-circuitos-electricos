function ejemplo_B_2()
  % Ejemplo B.2 (Alexander y Sadiku, 3.ª ed., sección B.1, p. A-11): de polar y exponencial a rectangular.
  % Ecuación (B.6): r∠θ = r cos θ + j r sen θ. a) 12∠-60°, b) -50∠285°, c) 8e^{j10°}, d) 20e^{-jπ/3} (radianes).
  % Octave imprime con printf sólo la parte real de un complejo: se imprimen real() e imag() por separado.
  % Respuesta del libro: a) 6 - j10.39, b) -12.94 + j48.3, c) 7.878 + j1.389, d) 10 - j17.32.
  z = [12 * exp(1i * (-60) * pi / 180), ...
       -50 * exp(1i * 285 * pi / 180), ...
       8 * exp(1i * 10 * pi / 180), ...
       20 * exp(-1i * pi / 3)];
  incisos = 'abcd';
  for k = 1:4
    printf('%s) parte real = %.6g\n', incisos(k), real(z(k)));
    printf('%s) parte imaginaria = %.6g\n', incisos(k), imag(z(k)));
  end
end
