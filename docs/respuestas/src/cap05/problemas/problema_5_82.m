function problema_5_82()
  % Problema 5.82 (Alexander y Sadiku, 3.ª ed., sección 5.10): CDA de cinco bits con salida de 0 a 7.75 V.
  % 11111 = 31 escalones: 7.75/31 V por escalón; el bit k pesa 2^k escalones.
  lsb = 7.75 / (2^5 - 1);   % 11111 = 31 escalones
  printf('bit menos significativo = %.6g V\n', lsb);
  printf('pesos del MSB al LSB = %s V\n', strjoin(arrayfun(@(x) sprintf('%.6g', x), lsb * 2.^(4:-1:0), 'UniformOutput', false), ', '));
end
