function problema_11_33()
  % Problema 11.33 (Alexander y Sadiku, 3.ª ed., sección 11.4): valor eficaz de un trapecio.
  % Valor eficaz: raíz del promedio de x² en un período, integrado tramo por tramo.
  Irms = rms_tramos({0, 1, [0 5]; 1, 3, 5; 3, 4, [20 -5]; 4, 6, 0}, 6);
  printf('Irms = %.6g A\n', Irms);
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
