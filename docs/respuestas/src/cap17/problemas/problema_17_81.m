function problema_17_81()
  % Problema 17.81 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): rectificada de onda completa en 1 Ω.
  % cn = -2/(pi (4n^2 - 1)), c0 = 2/pi; P = 1/2.
  p = 0.5;   % A^2/2 con A = 1 A, sobre 1 ohm
  n = 1:4;
  cn = -2 ./ (pi * (4 * n.^2 - 1));
  c0 = 2 / pi;
  printf('a) P = %s W\n', texto(p));
  printf('b) c1…c4 = %s A\n', texto(limpio(cn)));
  printf('c) fracción de cd = %s\n', texto(c0^2 / p));
  printf('d) fracción de n = 2 = %s\n', texto(2 * cn(2)^2 / p));
  printf('cn = %s\n', '$-\dfrac{2A}{\pi(4n^2 - 1)}$, $c_0 = \dfrac{2A}{\pi}$');
end

function x = limpio(x)
  % Pone en cero los restos de redondeo (menos de 1e-12 de la escala) y quita el signo de los ceros.
  escala = max([1, abs(x(:)).']);
  re = real(x);
  im = imag(x);
  re(abs(re) < 1e-12 * escala) = 0;
  im(abs(im) < 1e-12 * escala) = 0;
  if all(im == 0)
    x = re + 0;
  else
    x = complex(re + 0, im + 0);
  end
end

function s = texto(x)
  % Números con 6 cifras separados por comas; un complejo se escribe a+bj.
  partes = cell(1, numel(x));
  for k = 1:numel(x)
    if imag(x(k)) == 0
      partes{k} = sprintf('%.6g', real(x(k)));
    else
      partes{k} = sprintf('%.6g%+.6gj', real(x(k)), imag(x(k)));
    end
  end
  s = strjoin(partes, ', ');
end
