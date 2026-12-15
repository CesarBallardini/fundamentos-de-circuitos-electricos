function problema_17_24()
  % Problema 17.24 (Alexander y Sadiku, 3.ª ed., sección 17.3): rampas de 1 a 2 y de −2 a −1, impar, T = 2π.
  % Impar: bn = 2 (1 - 2 (-1)^n)/(n pi); f(pi/2) = 3/2.
  T = 2 * pi;   % período [s]
  a0 = 0;   % valor medio (cd)
  an = @(n) 0 * n;   % coeficientes de cos nω0t
  bn = @(n) 2 ./ (n * pi) .* (1 - 2 * (-1).^n);   % coeficientes de sen nω0t
  c0 = a0;
  cn = @(n) (an(n) - 1j * bn(n)) / 2;   % coeficientes complejos
  printf('bn = %s\n', '$\dfrac{2}{n\pi}\left[1 - 2(-1)^n\right]$ (an = 0, a0 = 0)');
  printf('a) a2 = %s\n', texto(0));
  printf('a) b2 = %s\n', texto(bn(2)));
  printf('b) ω = 10 rad/s: An∠φn = %s\n', texto(limpio(2 * cn(10))));
  printf('c) f(π/2) con n = 1…4 = %s\n', texto(sum(bn(1:4) .* sin((1:4) * pi / 2))));
  printf('c) f(π/2) exacto = %s\n', texto(1.5));
  printf('d) = %s\n', 'en $t = \pi/2$: $\tfrac32 = \tfrac{6}{\pi}\left(1 - \tfrac13 + \tfrac15 - \cdots\right)$, de donde $\tfrac{\pi}{4} = 1 - \tfrac13 + \tfrac15 - \cdots$');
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
