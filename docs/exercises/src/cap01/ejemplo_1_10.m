function varargout = ejemplo_1_10()
  % Ejemplo 1.10 (Alexander y Sadiku, 3.a ed., seccion 1.8): corriente por el resistor de 8 ohm
  % (figura 1.20). Planteo por lazos: incognitas [iA; iB], ambas en sentido horario.
  % Respuesta del libro: i8 = 0.25 A, v1 = 2 V.
  A = [2 + 8, -8;       % lazo A: -5 + 2 iA + 8 (iA - iB) = 0
       -8,     8 + 4];  % lazo B: 8 (iB - iA) + 4 iB - 3 = 0
  b = [5; 3];
  x = A \ b;
  iA = x(1); iB = x(2);
  i8 = iA - iB;
  v1 = 8*i8;
  P = [2*iA^2, 8*i8^2, 4*iB^2, 5*(-iA), 3*(-iB)];
  r = struct('A', A, 'b', b, 'iA', iA, 'iB', iB, 'i8', i8, 'v1', v1, 'P', P, 'sumaP', sum(P));
  if nargout > 0
    varargout{1} = r;
  else
    printf('iA = %.4f A\niB = %.4f A\ni8 = %.4f A\nv1 = %.4f V\n', iA, iB, i8, v1);
    printf('Suma de potencias absorbidas: %.2e W\n', r.sumaP);
  end
end

%!test
%! r = ejemplo_1_10();
%! assert(r.i8, 0.25, 1e-12);
%! assert(r.v1, 2, 1e-12);
%! assert(-r.iA, -1.5, 1e-12);
%! assert(r.iB, 1.25, 1e-12);
%! assert(r.sumaP, 0, 1e-9);
