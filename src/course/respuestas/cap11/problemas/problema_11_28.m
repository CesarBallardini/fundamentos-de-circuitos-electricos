function problema_11_28()
  % Problema 11.28 (Alexander y Sadiku, 3.ª ed., sección 11.4): valor eficaz de una rampa y su potencia en 2 Ω.
  % Valor eficaz: raíz del promedio de x² en un período, integrado tramo por tramo.
  Vrms = rms_tramos({0, 2, [0 4]; 2, 5, 0}, 5);
  printf('Vrms = %.6g V\n', Vrms);
  printf('P 2 Ω = %.6g W\n', Vrms^2 / 2);
end

function x = rms_tramos(tramos, periodo)
  % Valor eficaz de una onda polinómica por tramos que cubren un período.
  % tramos: una fila {t0, t1, [c0 c1 ...]} por tramo, con x(t) = c0 + c1 t + ... en t0 < t < t1.
  total = 0;
  for k = 1:size(tramos, 1)
    p = fliplr(tramos{k, 3});        % polyval usa el orden descendente
    primitiva = polyint(conv(p, p)); % primitiva de x^2
    total = total + polyval(primitiva, tramos{k, 2}) - polyval(primitiva, tramos{k, 1});
  end
  x = sqrt(total / periodo);
end
