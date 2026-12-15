function problema_11_29()
  % Problema 11.29 (Alexander y Sadiku, 3.ª ed., sección 11.4): valor eficaz de una onda triangular y su potencia.
  % Valor eficaz: raíz del promedio de x² en un período, integrado tramo por tramo.
  Irms = rms_tramos({0, 5, [0 2]; 5, 15, [20 -2]; 15, 20, [-40 2]}, 20);
  printf('Irms = %.6g A\n', Irms);
  printf('P 12 Ω = %.6g W\n', Irms^2 * 12);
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
