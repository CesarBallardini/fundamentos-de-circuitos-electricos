function problema_11_46()
  % Problema 11.46 (Alexander y Sadiku, 3.ª ed., sección 11.6): potencias de cuatro pares de fasores.
  % S = Vrms Irms*; fp = P/|S|, atrasado si Q > 0.
  % Una fila por inciso: [|V| ángulo |I| ángulo] (eficaces, grados)
  datos = [220 30 0.5 60; 250 -10 6.2 -25; 120 0 2.4 -15; 160 45 8.5 90];
  partes = 'abcd';
  for k = 1:4
    S = datos(k, 1) * exp(1i * deg2rad(datos(k, 2))) * conj(datos(k, 3) * exp(1i * deg2rad(datos(k, 4))));
    if imag(S) < 0
      tipo = 'adelantado';
    else
      tipo = 'atrasado';
    end
    printf('%s) S = %.6g%+.6gj VA\n', partes(k), real(S), imag(S));
    printf('%s) |S| = %.6g VA\n', partes(k), abs(S));
    printf('%s) P = %.6g W\n', partes(k), real(S));
    printf('%s) Q = %.6g VAR\n', partes(k), imag(S));
    printf('%s) fp = %.4f, %s\n', partes(k), real(S) / abs(S), tipo);
  end
end
