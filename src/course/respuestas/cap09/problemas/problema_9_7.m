function problema_9_7()
  % Problema 9.7 (Alexander y Sadiku, 3.ª ed., sección 9.3): la identidad de Euler.
  % f(0) = 1 y df/dphi = j f: es e^(j phi); se confirma con la serie de Taylor.
  iguales = true;
  for phi = [-3 -1 0.5 2 3]
    k = 0:39;
    serie = sum((1j * phi) .^ k ./ factorial(k));
    iguales = iguales && abs(complex(cos(phi), sin(phi)) - serie) < 1e-12;
  end
  if iguales
    texto = '$e^{j\phi}$';
  else
    texto = 'la serie no coincide';
  end
  printf('f(φ) = %s\n', texto);
end
