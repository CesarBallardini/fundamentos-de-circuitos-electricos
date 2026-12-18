function problema_17_79()
  % Problema 17.79 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): programa: la cuadrada de ±10.
  % Integrales (17.8) y (17.9) con integral(), separadas en el salto de t = 1.
  A = 10; T = 2; w0 = 2 * pi / T;
  opciones = {'AbsTol', 1e-12, 'RelTol', 1e-10};   % más estrictas: quadcc avisa que no las alcanza
  a0 = (integral(@(x) A + 0 * x, 0, 1, opciones{:}) + integral(@(x) -A + 0 * x, 1, 2, opciones{:})) / T;
  an = zeros(1, 10);
  bn = zeros(1, 10);
  for n = 1:10
    an(n) = 2 / T * (integral(@(x) A * cos(n * w0 * x), 0, 1, opciones{:}) ...
                     + integral(@(x) -A * cos(n * w0 * x), 1, 2, opciones{:}));
    bn(n) = 2 / T * (integral(@(x) A * sin(n * w0 * x), 0, 1, opciones{:}) ...
                     + integral(@(x) -A * sin(n * w0 * x), 1, 2, opciones{:}));
  end
  printf('a0 = %s\n', texto(limpio(a0)));
  printf('a1…a10 = %s\n', texto(limpio(an)));
  printf('b1…b10 = %s\n', texto(limpio(bn)));
  printf('fórmula = %s\n', '$b_n = \dfrac{40}{n\pi}$ para $n$ impar; $a_n = 0$');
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
