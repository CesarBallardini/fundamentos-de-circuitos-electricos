function problema_17_5()
  % Problema 17.5 (Alexander y Sadiku, 3.ª ed., sección 17.2): cuadrada asimétrica de 1 y −2, T = 2π.
  % z = 1 en 0 < t < pi y -2 en pi < t < 2 pi: a0 = -1/2, bn = 6/(n pi) para n impar.
  T = 2 * pi;   % período [s]
  a0 = -0.5;   % valor medio (cd)
  an = @(n) 0 * n;   % coeficientes de cos nω0t
  bn = @(n) 6 ./ (n * pi) .* mod(n, 2);   % coeficientes de sen nω0t
  printf('z(t) = %s\n', '$-\dfrac12 + \dfrac{6}{\pi}\displaystyle\sum_{n\ \text{impar}}\dfrac{1}{n}\,\text{sen}\,nt$');
  printf('a1…a5 = %s\n', texto(limpio(an(1:5))));
  printf('b1…b5 = %s\n', texto(limpio(bn(1:5))));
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
