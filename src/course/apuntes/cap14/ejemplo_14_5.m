function ejemplo_14_5()
  % Ejemplo 14.5 (Alexander y Sadiku, 3.ª ed., sección 14.4, pp. 626–628): un polo cuadrático con ζ mayor que 1.
  % H = (s + 1)/(s² + 60s + 100) = 0.01(1 + jω)/(1 + j0.6ω + (jω/10)²): ωn = 10 y 2ζωn = 60.
  % Respuesta del libro (corregida): ζ = 3; con ζ = 0, HdB = −40, −36.9 y −39.91 dB en ω = 0, 1 y 100.
  b = 60;
  c = 100;
  omega_n = sqrt(c);
  K = 1 / c;
  h_db_aprox = @(w) 20 * log10(K * abs(1 + 1i * w) / abs(1 - (w / omega_n)^2));   % con ζ = 0, como el libro
  printf('K = %.6g\n', K);
  printf('ωn = %.6g rad/s\n', omega_n);
  printf('ζ = %.6g\n', b / (2 * omega_n));
  printf('HdB en ω = 0 = %.6g dB\n', h_db_aprox(0));
  printf('HdB en ω = 1 con ζ = 0 = %.6g dB\n', h_db_aprox(1));
  printf('HdB en ω = 100 con ζ = 0 = %.6g dB\n', h_db_aprox(100));
end
